import asyncio, httpx2, pytest

from fasttransport.errors import APIError
from fastgws import GWSApi, GWSTransport


def test_from_discovery_url():
    url = 'https://www.googleapis.com/discovery/v1/apis/drive/v3/rest'
    api = asyncio.run(GWSApi.from_discovery_url(url))
    assert (api.service, api.version) == ('drive', 'v3')
    assert api.files.list.verb == 'GET'


def test_pages_retries():
    calls, p2_fail = [], [1]
    err = {'error': {'message': 'slow down', 'errors': [{'reason': 'userRateLimitExceeded'}]}}
    def handler(req):
        tok = req.url.params.get('pageToken')
        calls.append(tok)
        if tok == 'p2' and p2_fail[0]:
            p2_fail[0] -= 1
            return httpx2.Response(403, json=err, headers={'Retry-After': '0'})
        if tok is None: return httpx2.Response(200, json={'rows': [], 'nextPageToken': 'p2'})
        if tok == 'p2': return httpx2.Response(200, json={'rows': [{'id': 'a'}, {'id': 'b'}], 'nextPageToken': 'p3'})
        return httpx2.Response(200, json={'rows': [{'id': 'c'}]})

    base = 'https://demo.googleapis.com/'
    params = dict(pageToken=dict(type='string', location='query'), pageSize=dict(type='integer', location='query'))
    method = dict(id='demo.items.list', path='items', httpMethod='GET', parameters=params)
    doc = dict(name='demo', version='v1', rootUrl=base, servicePath='v1/', baseUrl=f'{base}v1/', resources=dict(items=dict(methods=dict(list=method))))
    async def run():
        async with httpx2.AsyncClient(transport=httpx2.MockTransport(handler)) as client:
            op = GWSApi('demo', doc=doc, transport=GWSTransport(client=client)).items.list
            req = op._prep((), dict(page_size=10, n_retries_=2))
            assert req.http['n_retries'] == 2 and 'n_retries_' not in req.params
            pages = [p async for p in op.pages(page_size=10, n_retries_=2)]
            assert [len(p.rows) for p in pages] == [0, 2, 1] and pages[1].rows[0].id == 'a' and calls == [None, 'p2', 'p2', 'p3']
            p2_fail[0] = 1
            with pytest.raises(APIError) as exc: [p async for p in op.pages(n_retries_=1)]
            assert exc.value.retryable and exc.value.status_code == 403 and exc.value.endpoint == 'GET /v1/items'
    asyncio.run(run())
