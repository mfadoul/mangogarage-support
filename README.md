# Mango Garage Support

The public support, privacy, and terms pages for the Mango Garage iOS app,
published with GitHub Pages from the root of `main`. The site is static HTML and
CSS with no JavaScript, analytics, forms, or sign-in.

Support contact: `papayamedley.app@gmail.com`

## Retention disclosure checkpoint

The backend's [retention and purchase disclosure plan](https://github.com/mfadoul/mangogarage-backend/blob/main/docs/RETENTION_AND_PURCHASE_DISCLOSURE_PLAN.md)
coordinates updates to `privacy.html` and `delete-account.html` with the iOS
manifest/in-app wording and deployed backend behavior. The November 27, 2026
private-testing policy incorporates the owner-approved finite purchase retention
schedule and observed temporary-record cleanup. Availability notices remain:
paid purchases and in-app Cloud Assist account deletion are not yet enabled.
The public release and exact App Store privacy answers require separate signed
release acceptance. Terms remain a separate release-review draft.

## Design and workflow references for maintainers

Updated December 3, 2026. The [backend actor guide](../mangogarage-backend/docs/diagrams/09-actor-workflows.md)
explains customer scans/purchases/deletion and separate owner-console workflows.
The [readiness index](../mangogarage-backend/docs/PRODUCTION_READINESS_PLAN.md)
tracks actual rollout gates. The admin console is a separate protected service;
these static public support pages do not provide administrative sign-in or data.

The iOS [current submission draft](../mangogarage-ios/docs/APP_STORE_SUBMISSION.md)
and [privacy worksheet](../mangogarage-ios/docs/APP_STORE_PRIVACY_DISCLOSURE_WORKSHEET.md)
must match the accepted signed app/backend before public release. The prepared
aggregate Usage page uses existing redacted telemetry; it does not enable optional
account-linked scan history or correction analytics. Public policy/availability
notices and stable page URLs remain unchanged by this documentation update.

## Pages

The app and App Store listing link to these paths, so keep them stable:

- `https://mfadoul.github.io/mangogarage-support/`
- `https://mfadoul.github.io/mangogarage-support/help.html`
- `https://mfadoul.github.io/mangogarage-support/privacy.html`
- `https://mfadoul.github.io/mangogarage-support/terms.html`
- `https://mfadoul.github.io/mangogarage-support/delete-account.html`
- `https://mfadoul.github.io/mangogarage-support/export-and-import.html`

Pushing to `main` republishes the site within a few minutes.
