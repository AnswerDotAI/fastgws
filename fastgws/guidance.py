r"""Agent guidance for fastgws: a foundation Google API client for building domain libraries and pyskills, with direct-use rules for its built-in domain clients.

notation: /why

- raw discovery (`GWSApi`, `fastgws.<Service>`): foundation layer for building domain libraries and pyskills; if asked to use it directly, check `list_pyskills()` for a higher-level library first and prompt the user before proceeding    /discovery clients expose every destructive method on an account
- sandbox: `fastgws` registers no `allow()` entries; direct use requires an unsandboxed session or an outer allowed wrapper
- building on `fastgws`: wrap `GWSApi` and `fastgws.auth` behind narrow-scope domain operations, separate reads from writes, and call `allow()` on the wrapper's own public surface rather than `GWSOpFunc`

## Direct-use carve-outs

- `fastgws.billing` (`doc(fastgws.billing)`): Cloud Billing, BigQuery, and Monitoring client (`Billing`, `bq_query`, `query_timeseries`); confirm before `Billing.ensure_export_dataset` or mutating SQL in `bq_query`/`Billing.query`
- `fastgws.admin` (`doc(fastgws.admin)`): `WorkspaceAdmin.drive_permissions(drives, user)` reads direct shared drive grants, not group access. Before `set_drive_role`, confirm the selected drives, user and role explicitly (can downgrade existing grants). Before every user or license change (`create_user`, `suspend_user`, `delete_user`, `assign_license`, `remove_license`), state the effect and get explicit confirmation. Check the domain's product and SKU before assigning a license.
- `fastgws.addons` (`doc(fastgws.addons)`): Workspace Add-ons developer deployment and test-installation client (`WorkspaceAddons`); confirm before mutating deployments or test installations (`deploy`, `install`, `ensure_installed`, `reinstall`, `uninstall`)
"""
