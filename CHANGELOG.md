# Release notes

<!-- do not remove -->

## 0.2.23

### New Features

- Add shared drive membership inspection and batch role updates to `WorkspaceAdmin` ([#34](https://github.com/AnswerDotAI/fastgws/pull/34)), thanks to [@jph00](https://github.com/jph00)


## 0.2.22

### New Features

- Adopt `fastspec` `_PreparedRequest` and shared `op.pages()` pagination ([#33](https://github.com/AnswerDotAI/fastgws/pull/33)), thanks to [@jph00](https://github.com/jph00)


## 0.2.21

### New Features

- Return the resolved project and dataset from Billing.export_tables ([#32](https://github.com/AnswerDotAI/fastgws/pull/32)), thanks to [@jph00](https://github.com/jph00)


## 0.2.20

### Bug Fixes

- Support FastSpec's on-demand operation help and share Google retry classification ([#31](https://github.com/AnswerDotAI/fastgws/pull/31)), thanks to [@jph00](https://github.com/jph00)


## 0.2.19

### Bug Fixes

- Send user names in the format required by Google Directory ([#30](https://github.com/AnswerDotAI/fastgws/pull/30)), thanks to [@jph00](https://github.com/jph00)


## 0.2.18

### New Features

- Use APIError.`retry_after`, override GWSTransport.decode with retries=0 ([#29](https://github.com/AnswerDotAI/fastgws/issues/29))


## 0.2.17

### New Features

- Set a retry limit per Google API call or page ([#28](https://github.com/AnswerDotAI/fastgws/pull/28)), thanks to [@jph00](https://github.com/jph00)


## 0.2.16

### Bug Fixes

- Refresh OAuth credentials when a request needs them ([#27](https://github.com/AnswerDotAI/fastgws/pull/27)), thanks to [@jph00](https://github.com/jph00)


## 0.2.15

### Bug Fixes

- Keep replacement credentials across retries ([#26](https://github.com/AnswerDotAI/fastgws/pull/26)), thanks to [@jph00](https://github.com/jph00)


## 0.2.14

### New Features

- Replace PySkill with agent guidance module; update package description and docs ([#25](https://github.com/AnswerDotAI/fastgws/issues/25))


## 0.2.13

### New Features

- Add fastgws.billing, `quota_project` support, cached discovery, and readable GWSObject repr ([#23](https://github.com/AnswerDotAI/fastgws/pull/23)), thanks to [@jph00](https://github.com/jph00)


## 0.2.12

### New Features

- Rework retry delays to honor RetryInfo and quota windows with `max_wait` cap, and rebuild HTTP batch encoding on h11 and EmailMessage ([#22](https://github.com/AnswerDotAI/fastgws/issues/22))


## 0.2.10

### New Features

- Delegate OAuth token handling to gclientid: drop local token code from fastgws.auth and re-export gclientid.creds functions ([#20](https://github.com/AnswerDotAI/fastgws/issues/20))


## 0.2.9

### New Features

- Import APIError from fasttransport ([#19](https://github.com/AnswerDotAI/fastgws/pull/19)), thanks to [@jph00](https://github.com/jph00)


## 0.2.8

### New Features

- Add WorkspaceAddons for Workspace Add-ons deployment and test installation ([#18](https://github.com/AnswerDotAI/fastgws/pull/18)), thanks to [@jph00](https://github.com/jph00)


## 0.2.7

### New Features

- Add resilient Google API clients and Workspace administration ([#17](https://github.com/AnswerDotAI/fastgws/pull/17)), thanks to [@jph00](https://github.com/jph00)
- Drop `batch_get` and the googleapiclient dependency ([#15](https://github.com/AnswerDotAI/fastgws/pull/15)), thanks to [@ncoop57](https://github.com/ncoop57)

### Bugs Squashed

- Apply `@allow` to the OAuth functions at definition ([#14](https://github.com/AnswerDotAI/fastgws/pull/14)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.2.6

### New Features

- Add split OAuth flow (`auth_url`/`finish_auth`) for agent-friendly auth ([#13](https://github.com/AnswerDotAI/fastgws/pull/13)), thanks to [@ncoop57](https://github.com/ncoop57)
- Pin version


## 0.2.5

### New Features

- Auto-refresh OAuth tokens non-blockingly during API calls ([#11](https://github.com/AnswerDotAI/fastgws/pull/11)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.2.4

### New Features

- Handle retries


## 0.2.3

### New Features

- Simplify auth


## 0.2.2

### New Features

- Add support for custom redirs and refreshing tokens


## 0.2.1

### New Features

- Add PySkill support for Google Workspace APIs ([#9](https://github.com/AnswerDotAI/fastgws/pull/9)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.2.0

### New Features

- Redesign fastgws to rely on fastspec for creating async Python clients to Google Workspace and APIs
