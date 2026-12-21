r"""Agent guidance for fastgws: a foundation Google API client for building domain libraries and pyskills, with direct-use rules for its built-in domain clients.

notation: /why

- raw discovery (`GWSApi`, `fastgws.<Service>`): foundation layer for building domain libraries and pyskills; if asked to use it directly, check `list_pyskills()` for a higher-level library first and prompt the user before proceeding    /discovery clients expose every destructive method on an account
- sandbox: `fastgws` registers no `allow()` entries; direct use requires an unsandboxed session or an outer allowed wrapper
- building on `fastgws`: wrap `GWSApi` and `fastgws.auth` behind narrow-scope domain operations, separate reads from writes, and call `allow()` on the wrapper's own public surface rather than `GWSOpFunc`
- helpers (`doc(fastgws.helpers)`): reusable response and query helpers (`iso_utc`, `gmail_headers`, `gmail_body`, `calendar_freebusy`) for domain wrappers and read-only Calendar availability checks

## Direct-use carve-outs

- `fastgws.billing` (`doc(fastgws.billing)`): Cloud Billing, BigQuery, and Monitoring client (`Billing`, `bq_query`, `query_timeseries`); confirm before `Billing.ensure_export_dataset` or mutating SQL in `bq_query`/`Billing.query`
- `fastgws.admin` (`doc(fastgws.admin)`): Workspace user and license administration (`WorkspaceAdmin`); every method mutates accounts or licenses (`create_user`, `suspend_user`, `delete_user`, `assign_license`, `remove_license`); check the domain's existing product and SKU before assigning a license, state the effect, and get explicit user confirmation before every call
- `fastgws.addons` (`doc(fastgws.addons)`): Workspace Add-ons developer deployment and test-installation client (`WorkspaceAddons`); confirm before mutating deployments or test installations (`deploy`, `install`, `ensure_installed`, `reinstall`, `uninstall`)
"""
