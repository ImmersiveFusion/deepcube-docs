---
description: Version history for DeepCube&trade; Web, newest first.
---

# DeepCube Web Release Notes

## Version History

### 4.0.32 <small>December 13, 2026</small> { id="4.0.32" }

**Introduction:**

A search on **Traces** or **Logs** now stops after 20 seconds and says so, instead of loading for a minute or more.

**Improvements:**

- **Searches Stop in Time**: A search on **Traces** or **Logs** that cannot finish within 20 seconds now stops and says "The search took longer than 20 seconds. Choose a shorter time range or add filters, then try again." In the Platform API, `POST /apm/traces/{gridSecondaryId}` and `POST /apm/logs/{gridSecondaryId}` answer `504` with the code `QUERY_TIMEOUT` and `timeoutSeconds`; send a narrower request rather than the same one again.

**Bug Fixes:**

- Security fixes.

**Known Issues:**

- A long range on a busy grid, such as 30 days, can reach the 20-second limit on **Traces** and show the message instead of traces.
- In DeepCube, Tessa can answer that she is busy when she is not. We are working on a fix.

### 4.0.31 <small>December 7, 2026</small> { id="4.0.31" }

**Introduction:**

**Explore live grids** in the menu opens a gallery of live demo grids. Services that someone ruled out in an investigation are now marked on the service map.

**New Features:**

- **Explore Live Grids**: **Explore live grids** in the menu opens a gallery of our demo grids, which you can filter by topic. **Live** grids are streaming now. **Interactive** grids stay empty until you start a scenario. **Make your own** takes you to sign-up or to Quick Start.
- **Ruled Out on the Map**: On **Services**, a service that someone ruled out in an investigation carries a **Ruled out** mark on the map and in the table. A grid with a current rule-out opens on the map.

**Improvements:**

- **A New Welcome**: The first-visit welcome offers **See a live system**, which opens a live demo grid, and **Get your own grid**. **Choose a grid** appears once you have a grid of your own.
- **Organization, Not Tenant**: The Settings and Profile pages now say organization where they said tenant, and the Settings group is called **Your setup**. The Platform API still says `tenant`.
- **Contrast Themes**: The service map and its view switch are readable in Windows contrast themes.

**Known Issues:**

- The gallery's text is not translated yet, and shows in English whatever language you choose.
- A rule-out made by someone else can take up to a minute to appear as a **Ruled out** mark on your map.

### 4.0.29 <small>December 6, 2026</small> { id="4.0.29" }

**Introduction:**

The Metrics page lists the metrics your services report again, and messaging charts no longer show a 0 they did not measure.

**Improvements:**

- **Known Metrics on the Metrics Page**: The list of metrics your services report that no chart covers yet loads again. It lists the metrics DeepCube knows by name, from the last 24 hours of the range. Metrics your services define themselves are not listed yet.

**Bug Fixes:**

- Fixed three messaging charts, **Lost Producer Requests**, **Producer Requests** and **Consumer Executes**, showing 0 when no messaging metric had arrived. They now show no data.

### 4.0.28 <small>December 4, 2026</small> { id="4.0.28" }

**Introduction:**

A new account now opens on Home. A public grid's Home reads as a tour, and the Platform API's version history follows a service through its renames. If you call `service-versions` from a script or the C# SDK, read **Breaking Changes** first.

**Breaking Changes:**

- **Version History Is Capped**: `GET /apm/grids/{gridSecondaryId}/service-versions` now returns at most 50 versions for each reported service name, the newest ones, and marks a capped row with `serviceVersionsCapped`. It cuts `version` at 128 characters and marks it with `versionTruncated`. In the C# SDK, the generated client has a new last argument, `nodeId`: pass `null` to keep the old behaviour. TypeScript calls are unchanged.
- **Plans Sold by Inquiry**: Adding a plan that is sold by inquiry through the Platform API now returns `422` with the code `PLAN_BY_INQUIRY`, the plans' names and the address to contact.

**Improvements:**

- **Version History Through Renames (Platform API)**: Pass `nodeId` to `service-versions` to read one service's versions across its renames. Rows add `resolvedNodeId`, `resolvedServiceName` and `currentForNode`, and the page adds `resolution` and `readCapped`. After a rollback, the current version is the one rolled back to.
- **New Accounts Open on Home**: After sign-up, DeepCube Web opens on Home with the welcome, not on the page this browser showed last.
- **Public Grids Read as a Tour**: A public grid's Home says it is read only and offers **Get your own grid**, instead of the setup steps.
- **Quick Start Plan Step**: The plan step shows your grid and Tessa in two sections, and every plan card has the same rows.

**Bug Fixes:**

- Fixed an investigation name over 128 characters failing with `500`. It now returns `400` with the code `VALIDATION_FAILED`.

### 4.0.27 <small>November 29, 2026</small> { id="4.0.27" }

**Introduction:**

Home no longer mistakes a quiet grid for a new one, and version history answers for long ranges. A span now counts as an error only when it was stored as failed, so some error rates can drop.

**Improvements:**

- **Errors Follow the Stored Stage**: A span counts as an error only when it was stored as failed. A span that only recorded an exception event no longer counts, so endpoint and service error rates can be lower where that was common.
- **The Demo Opens a Live Grid**: The welcome, Home and the **Demo** button now open a live demo grid.

**Bug Fixes:**

- Fixed Home saying a grid was waiting for its first telemetry after an hour without data. It now looks back 7 days.
- Fixed version history not answering for a 14-day range.

### 4.0.26 <small>November 25, 2026</small> { id="4.0.26" }

**Introduction:**

An owner can now delete a grid's API key. Rotating a key keeps it working. Tessa no longer stops partway through a diagnosis because she has reached a rate limit.

**New Features:**

- **Delete a Grid's API Key**: On a grid's **Instrument** page in **Settings**, an owner can choose **Delete key**. Apps using the key stop sending telemetry to the grid within about a minute. In the Platform API, `DELETE /api-keys/grids/{gridSecondaryId}/{name}` deletes a key, needs the `manage` scope and an owner, and answers `204`.

**Improvements:**

- **Rotating Keeps the Key**: Rotating a grid's key keeps the same key, so apps using it keep sending. See [API Keys](../../Getting-Started/Api-Key/index.md) for when to rotate and when to delete.
- **Demo Grids**: Home on a public demo grid no longer offers to instrument it.
- **Plans Sold by Inquiry**: Plan cards for plans sold by inquiry now say **By inquiry**, with **Talk to us**, instead of **Coming soon**.
- **A Start Free Address**: https://web.deepcube.ai/apm?start=free opens the sign-up page, instead of sign-in.

**Bug Fixes:**

- Fixed Tessa stopping partway through a diagnosis because her chat and diagnostics requests reached the rate limit. These limits are now higher, and are counted per person.
- Fixed callers using a personal access token sharing one rate limit per IP address. Each person now has their own.
- Every rate-limited response (`429`) now carries `Retry-After`.

### 4.0.25 <small>November 23, 2026</small> { id="4.0.25" }

**Introduction:**

This update includes the changes from 4.0.24, which did not reach production on its own. The first change of grid plan is free, the sign-in page opens in your theme, a Lost trace says what is missing, and paid plans no longer read FREE when you choose one.

**Improvements:**

- **Sign-In in Your Theme**: The sign-in page at id.deepcube.ai opens in the theme you chose in DeepCube Web: **System**, **Light** or **Dark**.
- **Lost Traces Say Why**: On **Traces**, a Lost trace keeps its amber label and shows **missing spans** beside it. In the trace panel, its status reads **Lost, missing spans**.
- **The First Grid-Plan Change Is Free**: The first change of grid plan on a subscription carries no plan change fee; the fee applies from the second change. Moving to Start, adding a grid to a subscription that has only Tessa, and removing the grid never carry it. In the Platform API, `GET /subscriptions/{subscriptionSecondaryId}` returns `freeGridPlanChangesRemaining`, and `PUT` can answer `409` with the code `GRID_PLAN_CHANGE_CONFLICT` when another plan change was saved first: read the subscription again and retry.

**Bug Fixes:**

- Security fixes.
- Fixed every paid plan reading FREE in the plan picker during sign-up and in **Settings**. Only the free Start plan reads free.

### 4.0.23 <small>November 17, 2026</small> { id="4.0.23" }

**Introduction:**

Opening DeepCube Web while signed out now takes you straight to sign-in, and the first screens a new user sees have new wording.

**Improvements:**

- **Straight to Sign-In**: Opening web.deepcube.ai while signed out takes you straight to sign-in.
- **First-Run Wording**: The welcome, Home before your first grid, and Quick Start have new wording. On Home, **Set up my grid** starts Quick Start.
- **An Email for Receipts**: Quick Start now asks for an email for receipts and account notices, and needs it to continue.

**Bug Fixes:**

- Security fixes.

### 4.0.22 <small>November 17, 2026</small> { id="4.0.22" }

**Introduction:**

A fix for first-time visitors, and one change for API callers who save a position.

**Breaking Changes:**

- **Saving a Position Needs `If-Match` (Platform API)**: Once a position exists, `PUT /users/me/positions/{gridSecondaryId}` needs the `If-Match` header with the `etag` you read. Without it, the answer is `428` with the code `PRECONDITION_REQUIRED`. With an out-of-date value, it is `412` with the code `PRECONDITION_FAILED`. Nothing is saved in either case.

**Bug Fixes:**

- Fixed web.deepcube.ai never finishing loading for some first-time visitors who were not signed in.

### 4.0.21 <small>November 16, 2026</small> { id="4.0.21" }

**Introduction:**

You can now rename an investigation.

**New Features:**

- **Rename an Investigation**: In the investigation's panel, select the pencil beside its name, type a new one, and press Enter or **Save**. A name is 1 to 128 characters, and everyone on the grid sees the new name at once. In the Platform API, `PATCH /apm/tracks/{trackSecondaryId}` with `{ "name": "..." }` renames it, and an invalid name answers `400` with the code `VALIDATION_FAILED`.

### 4.0.20 <small>November 15, 2026</small> { id="4.0.20" }

**Introduction:**

The free Start plan no longer asks for a card. A card that expires this month now counts as valid until the month ends. The Platform API's service map reports p95 latency for each service.

**Improvements:**

- **Start Needs No Card**: The Quick Start wizard no longer asks for a card when your cart holds only the free Start plan; it says no card is needed. A paid plan or a paid add-on, such as Tessa, still needs a valid card, and so does moving from Start to a paid plan later. If you change to a paid plan in **Settings** and the billing profile has no valid card, the form says to add a card first, and nothing is saved. A subscription already on a paid plan is not checked again.
- **p95 on the Service Map (Platform API)**: `GET /apm/diagnostics/{gridSecondaryId}/services` now returns `p95LatencyMs` for each service, in milliseconds, next to p99. It comes from the same sample as p99, at most 1,000 of the service's spans, so it is never higher than p99. The Moment API (`GET /apm/grids/{gridSecondaryId}/moment`) declares a `p95LatencyMs` tile; like its other figure tiles, it is not populated yet. This is an addition.

**Bug Fixes:**

- Fixed a card being treated as expired from the first day of its expiry month. It is now valid through the last day of that month.

**Known Issues:**

- The service map in the app still offers **Duration p99**, not p95.

### 4.0.19 <small>November 8, 2026</small> { id="4.0.19" }

**Introduction:**

A major release that rolls up everything since 3.189.0. DeepCube&trade; Web is redesigned from end to end and now lives at **web.deepcube.ai**, which also serves the Platform API; you sign in at **id.deepcube.ai**. If you call the Platform API from a script or tool, read **Breaking Changes** first. The [Guides](Guides/index.md) walk through every screen.

**Breaking Changes:**

- **The Platform API Moved to web.deepcube.ai**: The Platform API is now served from `https://web.deepcube.ai`, with the same paths. Since October 29, 2026, `api-azure.deepcube.ai` and `api-my.deepcube.ai` no longer answer, so a client still using them fails to connect. Point your clients at `https://web.deepcube.ai`, and update any firewall allow-list that names the old hosts. If the client also sends a Microsoft Entra ID token, see the next item.
- **Microsoft Entra ID Tokens Are Refused**: The Platform API no longer accepts access tokens issued by Microsoft Entra ID or Azure AD B2C; a request that sends one gets `401`. Use a personal access token instead.
- **Scopes Replace `member`**: A personal access token now carries one or more of `read`, `write`, `manage` and `credentials`. A grid's telemetry key carries `otlp`, as before. The scopes are independent, so `manage` does not include `read`. A token without the scope an action needs gets `403` with the code `INSUFFICIENT_SCOPE`.
- **Tokens That Carry Only `member` Stop Working**: The old `member` scope grants nothing and can no longer be requested, so a token that carries only `member` reaches no endpoint. Create a new token with the scopes it needs.
- **DeepCube User IDs Only**: The Platform API no longer returns or accepts the user ID from your sign-in provider. User IDs in permission lists are DeepCube's own, and in `GET /users/authorized-users` the `externalId` field is now `secondaryId`.
- **Deleting a Grid with Investigations Needs Confirmation**: `DELETE /grids/{gridSecondaryId}` on a grid that has investigations returns `409` with the code `GRID_HAS_INVESTIGATIONS` and their counts. Send it again with `?confirm=deleteInvestigations` to delete them with the grid. Deleting an environment follows the same rule.
- **`totalCount` on Traces and Logs Counts Every Match**: In `POST /apm/traces/{gridSecondaryId}` and `POST /apm/logs/{gridSecondaryId}`, `totalCount` is now the number of every match, not of the items returned. To know whether more remain, check for `nextLink`.
- **`403` for a Grid You Can See**: When you have a role on a grid but not one high enough for an action, the Platform API now answers `403` instead of `404`. A grid you have no role on still answers `404`.
- **Rotating a Grid Key Returns No Key**: `POST /grids/{gridSecondaryId}/encryption-key/rotation` now answers `204` with no response body; the new key is not returned. If your script read the key from the response, remove that step. The DeepCube apps receive the grid's current keys when they open the grid, so they need no change.
- **Metric Storage Responses No Longer Return `password`**: The list (`GET /storages/metrics`) and the responses to creating, editing and deleting a metric storage no longer include `password`. `GET /storages/metrics/{metricStorageSecondaryId}` returns it only to an owner of the storage signed in interactively; a personal access token gets the record without it. Remove any code that reads `password` from these responses.

**The Redesigned App:**

- **Header, Menu and Command Palette**: Every page sits in a new frame. The header holds the environment and grid switchers, the time range, the energy bar, notifications, help and your account menu, where you choose System, Light or Dark. The menu groups pages under Signals, Investigate and Reliability. Press Ctrl+K (Cmd+K on a Mac) to jump to a page or switch grids. See [Getting around](Guides/Getting-around.md).
- **Time Range**: Type a range such as `3h` or `today`, pick a preset or set exact times, and drag across any time chart to zoom into that span.
- **Home**: A grid opens on Home. Before telemetry arrives it walks you through instrumenting your application; after, it shows the grid's busiest services.
- **Insights**: Requests, errors, latency and Apdex compared with the previous period, what needs attention, and the top endpoints. See [Insights](Guides/Insights.md).
- **Services and Endpoints**: **Services** lists every service with its health, current version and key figures, or shows them as a map. **Endpoints** lists every route over the whole range. A service or endpoint opens a panel with its charts, routes, deployments and errors. See [Services](Guides/Services.md) and [Endpoints](Guides/Endpoints.md).
- **Traces and Logs**: A filter column, an **Errors only** switch, and lists that keep loading as you scroll, with the real total. **Lines over time** on Logs now counts the whole range. A trace is listed by its root span, so a trace whose root span falls outside the range is not shown. See [Traces](Guides/Traces.md) and [Logs](Guides/Logs.md).
- **Detail Panels**: Opening a trace, span, log, service or endpoint adds a panel beside the list. Panels stack, and Back or Esc closes the top one. A trace's **Snapshot** tab shows the services around it, and replaces Around This Span and Around This Log.
- **Metrics**: Pick a chart from a fixed catalog (HTTP, messaging, database, memory and CPU), choose how it is calculated and grouped, and show it as a line, area, bars or a number. Metrics your services report that no chart covers yet are listed. See [Metrics](Guides/Metrics.md).
- **Investigations**: Save what you are looking at as a clip in an investigation, and rule services out as you go, with the full history of each ruling. See [Investigations](Guides/Investigations.md).
- **Settings and Profile**: Every Settings page has been redesigned, with an Overview, Utilization of Tessa by tenant, grid and person, and a grid's energy on Utilization. Profile has Account, Energy (now with requests by day), Achievements and Preferences. See [Profile and energy](Guides/Profile-and-Energy.md).
- **Clearer States**: Every chart and widget says whether it is loading, empty, failed or partial, and a missing value shows as missing rather than as 0. An error gives one plain sentence and an ID you can copy for support.

**Sign-In and Addresses:**

- **One Address**: DeepCube Web is at **web.deepcube.ai**. my.deepcube.ai, azure.deepcube.ai and portal.deepcube.ai redirect there with the same path and query, so existing links keep working.
- **Sign-In at id.deepcube.ai**: The sign-in page is a single card. The first time you sign in with the Microsoft account you used before, you land on your existing DeepCube account with its grids and roles. Accounts are never matched by email address.
- **Back to Where You Were**: Signing out and back in returns you to the page you were on.

**API Keys and Personal Access Tokens:**

- **One Token Page**: Create and manage personal access tokens on **Settings > Access > Personal access tokens**. **Profile > Account** links there.
- **Choose What a Token Can Do**: Pick View (the default), Investigate or Manage, add credentials separately if the token must create keys, give it a name, and choose 7, 30 or 90 days. The token is shown once.
- **List and Revoke**: The page lists your tokens with their scopes, dates, when each was last used, and its status. **Revoke** stops a token on its next request. In the Platform API, `GET /tokens/personal-access` lists your tokens and `POST /tokens/personal-access/{tokenSecondaryId}/actions/revoke` revokes one.
- **Grid API Keys**: A grid's Instrument page masks the stored telemetry key until you choose **Show**, and asks before rotating it.
- **New Token Issuer**: New personal access tokens are issued by `https://web.deepcube.ai/pat`. Tokens issued by `https://id.deepcube.ai` are still accepted.

**Platform API:**

- **New Endpoints**: Rulings and proposals (`/apm/grids/{gridSecondaryId}/rulings`, `/proposals`, `/assertion-audits`), saved positions (`/users/me/positions`), every route (`/apm/grids/{gridSecondaryId}/endpoints`), every version a service ran (`/service-versions`), the metrics a grid reported (`/apm/grids/{gridSecondaryId}/metrics`), a log histogram (`POST /apm/logs/{gridSecondaryId}/histogram`) and your own record (`GET /users/me`).
- **Paging Traces and Logs**: `POST /apm/traces/{gridSecondaryId}` and `POST /apm/logs/{gridSecondaryId}` take `cursor` and `limit` and return `nextLink`.
- **Additions**: Responses that describe a service carry its `nodeId`. Service detail adds p95, per-route errors and downstream calls. Chat accepts `toolChoice` (`auto`, `none` or `required`). These are additions.
- **Rate Limits per Person**: Rate limits for personal access tokens and signed-in callers are counted per person instead of per IP address.

**Bug Fixes:**

- Security fixes.
- Fixed creating a personal access token failing with `400`.
- Fixed node billing recording 0 nodes for some billing cycles, and the grid list showing 0 nodes for every grid.
- Fixed deleting a grid that had tracks or sessions failing with `500`.
- Fixed reloading a page with a detail panel open showing an error instead of the page.
- Fixed a shared link for a range such as Last 3 hours reopening as 45 minutes.
- Fixed Tessa's voice being refused while the energy bar still showed energy left.
- Fixed one busy caller of the endpoints that need no sign-in using up the rate limit for everyone.

**Known Issues:**

- **SLOs** is coming soon.
- Tokens created before the token list existed are not listed and cannot be revoked. They stay valid until they expire.
- The Moment API's figure tiles are not populated yet: every tile names a reason instead of a value.
- **Profile > Account** shows **Member since** November 7, 2026 for accounts created before that date.
- Time travel, replaying a grid over a period, remains unavailable. Snapshot shows the services at a single time.

### 3.189.0 <small>October 13, 2026</small> { id="3.189.0" }

**Introduction:**

This release rolls up everything since 3.183.0, and the theme is seeing the rest of the grid at the moment something happened. A new Snapshot page, and a tab on every trace and log, show which services sent traces at that time, and when that cannot be known they say why instead of showing an empty list. In the API, the grid graph now keeps one node per service through restarts, which changes the shape of its nodes. The node count for a billing cycle is now rounded down.

**New Features:**

- **Snapshot**: A new **Snapshot** page, under Traces and Logs in the menu, shows how a grid was doing over the range selected in the time range picker. It has the same Apdex, request rate, error rate and p90 charts as the trace and log lists, and lists the services that sent traces in the last 5 minutes of the range. It replaces the Moment page and the Grid Summary tab of earlier builds.
- **Around This Span and Around This Log**: Trace and log details have a new tab listing every service that sent traces in the 5 minutes before the span or log line, with that span's or line's own service first and marked. **See the whole grid at this time** opens the Snapshot page on the 15 minutes ending there.
- **A Snapshot Says What It Cannot See**: If the data for a time is still arriving, the snapshot shows the newest time whose data is complete, and warns that the time is too recent only if even that is incomplete. If the services at a time cannot be determined, the snapshot gives the reason instead of an empty list, and says that a missing service means there is no information about it, not that it was down. A time whose data has aged out says the data has been removed. If loading fails, the snapshot says so and offers **Try again**.
- **Moment API**: `GET /apm/grids/{gridSecondaryId}/moment?at=` lists the services that sent traces (spans) in the 5 minutes up to the requested time, or names the reason in `state.withheld` when that could not be measured. `at` is required (a time with no offset is read as UTC), and `window` is an ISO 8601 duration (default `PT15M`, at most `PT1H`) that sets the period for the graph and figures, not the 5-minute services list; a missing `at`, an invalid `window` or an `include` other than `graph` returns `400`, and a grid you have no role on returns `404`. `include=graph` adds the grid graph for the moment's own window, in the same shape as `GET /apm/grids/{gridSecondaryId}/graph`, or `null` when the data cannot support one. `evidence.expiresAt` states when the moment's data is no longer available. The readings that change on every request are returned in the `X-Moment-Watermark` and `X-Moment-Retention-Floor` headers, not the body. Like trace and log queries, the moment and graph endpoints are rate limited and answer `429` when the limit is reached.

**Improvements:**

- **Grid Graph: One Node per Service (Breaking Change)**: In `GET /apm/grids/{gridSecondaryId}/graph`, each service node is now a whole service, with the instances that sent spans in the window listed in `instances` for display, so a restart or a rolling deploy keeps the same node instead of replacing it. Separate per-instance nodes are no longer returned, `identity.instance` is always `null`, `metrics.scope` is always `own`, and the `anchorId` and `level` fields are removed. Clients that keyed on instance nodes or read any of these fields need updating.
- **Refused Requests Count as Errors in the Graph**: A request refused with `429` now counts toward a node's error rate in the grid graph. It used to count as a success, so a service refusing most of its traffic could look healthy. Dashboards or alerts built on a node's `errorRate` may show higher values from this release.
- **Log Details Match Trace Details**: Opening a log now shows the log line itself above its trace, and the log view has the same Span View, Network Graph, Log Summary, Error Summary and Events tabs as the trace view. The Events tab used to show a "next release" placeholder.
- **The Detail Panel Leaves the List in View**: The panel that opens from a trace or log now takes about half the window instead of nearly all of it, so the list you opened it from stays beside it. On windows 1280 pixels wide or narrower it still takes most of the screen.
- **Plainer Alert Summary**: The diagnostics alert summary no longer reports "active alerts". It now says whether any service exceeded its thresholds in the window checked, and states that nothing is monitoring between checks.
- **Fewer Third-Party Scripts**: DeepCube Web no longer loads Google Analytics. The affiliate tracking script now loads only for visitors who arrived through an affiliate referral link, or who return carrying its tracking cookie, and pages now send only their origin to other sites as the referrer.

**Bug Fixes:**

- Security fixes to grid access and data isolation.
- Fixed the node count for a billing cycle being rounded to the nearest whole node. The cycle average is now rounded down instead, so an average of 6.67 nodes is billed as 6, not 7.
- Fixed editing a subscription resetting its metered node count to 1 until the next nightly usage update. An edit now leaves the items already on the subscription untouched.
- Fixed `GET /apm/grids/{gridSecondaryId}/moment` failing with `500` on every request in earlier builds.
- Fixed entering an instance returning a `routingKeyPrefix` that nothing ever published to, so a client that subscribed with it received nothing. The field is now null.
- Fixed the plan label beside the energy bar, such as "Personal subscription", running under the notification bell in the header.

**Known Issues:**

- The Moment API's figure tiles are not populated yet: every tile names a reason instead of a value. On a very busy grid, with more than 50,000 spans in the 5 minutes, the services list is also withheld, with the reason given.
- Time travel, replaying a grid over a period, remains unavailable. Snapshot shows the services at a single time.
- In some cases a new subscription is created without the plan details its grids need, and creating a grid on it is refused until the subscription is corrected.
- When creating a personal access token is refused, the API returns `403` with no machine-readable reason, or `404` for a grid or hub you cannot see. Do not retry a `403` automatically.

### 3.183.0 <small>October 1, 2026</small> { id="3.183.0" }

**Introduction:**

This release rolls up everything since 3.177.5, and the theme is being charged for what you actually did. Tessa now counts your conversation with her against your energy, not the fixed instructions sent ahead of every turn, so a visitor to a public grid is no longer stopped after one message. An invitation now grants nothing until it is accepted. Several billing fixes make each subscription pay for its own usage, and the API returns real HTTP status codes in place of server errors.

**New Features:**

- **Grid Graph Endpoint**: `GET /apm/grids/{gridSecondaryId}/graph` returns a grid's services and the connections between them as a single graph. If you lack a role on the grid, this route answers `404`, the same as for a grid that does not exist, so it never reveals which grid IDs are real.
- **Token Exchange Endpoint**: `POST /oauth2/token` follows the standard OAuth token exchange (RFC 8693): send a form-encoded body, and the `subject_token` must be the same credential you present on the request, or the call fails with `invalid_grant`. It swaps your credential for a one-hour credential that records an actor acting on your behalf, designed to identify Tessa when she acts for you. A credential issued this way cannot create a personal access token.

**Improvements:**

- **Tessa Charges for Your Message, Not the Setup**: Every Tessa request carries a large, fixed block of instructions, and of tool definitions when tools are in use, ahead of what you type. It used to be charged to you whenever the provider's short-lived cache had expired, so the same message could cost many times more on a quiet day than on a busy one. That reusable block is now credited back, so you are charged for the conversation itself: your messages, what you attach and Tessa's replies.
- **Usage Limits Agree with the Energy Bar**: Limits now count usage against whoever actually paid for it, the grid you are visiting or your own subscription, so the check that refuses a request counts usage the way the energy bar does.
- **Refusals Say Whose Allowance Ran Out**: When a request is refused, the message now names the budget that is used up: the grid's visitor allowance, or your own subscription for the current period.
- **Chat Without Tools Is Now Counted**: Tessa requests that use no tools used to record no usage. They now count toward your energy like any other request.
- **Grid Nodes Billed over the Days a Grid Reported**: A grid's node count is now averaged over the days it sent telemetry, rather than over every day of the billing cycle. A day with no telemetry, for example while an API key has expired, no longer pulls your bill down for the rest of the cycle. A grid that is switched off for part of the cycle now bills its average size while it was running, which is more than before. Averages are rounded to the nearest whole node.
- **Invitations Must Be Accepted**: Every invitation that is created is now pending and sends its link, even when the address already has an account. Access starts only when the invitee signs in and accepts, and an invitation for access the person already has is refused. The "permission granted" email that used to go out before anyone had accepted is no longer sent.
- **Clearer API Errors**: Requests that used to fail with `500` now return a status you can act on. A malformed or all-zero grid, environment or instance ID returns `404`. Chat and speech return `404` for an unknown user or a caller who is not an active participant, `429` when energy is exhausted (with a `Retry-After` header when the recharge time is known), and `503` when speech is not configured. Entering an instance while a model is briefly unavailable returns `503`. Errors use the standard RFC 9457 problem details format, except on `POST /oauth2/token`, which answers with standard OAuth error codes.
- **API Limits**: Trace and log queries now reject a range wider than 31 days, which still covers the Last 30 Days, This Month and Last Month presets, and reject a range whose start is after its end, both with `400`. Rate limits now apply to trace and log queries, diagnostics, chat, speech, energy detail, products and subscription changes, and to some endpoints that need no sign-in, which are limited per IP address. A rate-limited request returns `429`, the same status as exhausted energy; only the energy case carries `Retry-After`.
- **Secrets Are Never Cached**: The responses that carry a password, key or token now always carry `Cache-Control: no-store`, so browsers and proxies do not store them.
- **Images Without a Caption**: A chat request that sends client tools, including the streaming chat request, can now include an image with no text prompt, so you no longer need a placeholder caption. Clients generated from an earlier version of the API still require a prompt until they are regenerated.

**Bug Fixes:**

- Security fixes to grid access and data isolation.
- Fixed certain Tessa messages tying up the server for several seconds.
- Fixed a security advisory in a third-party dependency (CVE-2026-26127, denial of service).
- Fixed Tessa refusing messages after only a few turns while your budget was still unspent, because the check made before each message counted the fixed instructions that billing credits back.
- Fixed Tessa refusing every message for the rest of the day once a daily total was passed, even when the current period still had budget and the energy bar showed it.
- Fixed your personal Tessa use (home space and private grids) being charged to a public grid's visitor allowance.
- Fixed subscriptions that share one billing profile being billed the same usage figure, so a seat or node count from one subscription could be applied to the other. Each subscription is now billed its own usage.
- Fixed editing a subscription failing with "Grid quality tier was not resolved for this subscription".
- Fixed a subscription edit sent through the API without `addOns` silently adding default add-ons. Leaving `addOns` out now means no add-on change.
- Fixed inviting an email address that is shared by two accounts failing outright.
- Fixed an invitee with an email address longer than 64 characters failing their first sign-in after being invited.

**Known Issues:**

- Time travel remains unavailable while replay is being reworked.
- In some cases a new subscription is created without the plan details its grids need, and creating a grid on it is refused until the subscription is corrected.
- When creating a personal access token is refused, the API returns `403` with no machine-readable reason, or `404` for a grid or hub you cannot see. Do not retry a `403` automatically.

### 3.177.5 <small>August 30, 2026</small> { id="3.177.5" }

**Introduction:**

This release rolls up everything since 3.172.3, and the theme is charts that tell you the truth. Every chart on the Insights board was rewritten against the current telemetry, values now read in units a person can scan, and an empty panel now says which kind of empty it is. A billing fix also corrects node counts for accounts running several grids.

**Improvements:**

- **Every Insights Chart Rewritten**: All 32 charts were rebuilt against the current telemetry. The old queries did not fail, they rendered plausible but wrong numbers: latency percentiles computed over too few samples, per-route breakdowns collapsing into one unlabelled group, and an error rate that missed server errors returned cleanly. Error rate is now the share of failed responses, and rate windows are wide enough to hold enough samples to be meaningful.
- **Readable Chart Values**: Sub-second latency now reads as `450ms` rather than `0.450s`, axis units and decimal places are honoured everywhere, and the numeral that sat over every point of Request Rate is gone.
- **Absence No Longer Reads as Zero**: A missing value used to render as `0`, which is indistinguishable from genuinely measuring zero. Only a real zero prints a zero now.
- **Empty Panels Explain Themselves**: A panel with nothing in it now says whether the query failed or simply had no data, and a table chart with rows loaded no longer paints blank.

**Bug Fixes:**

- Fixed node metering counting same-named nodes across different grids as one node. Accounts running several grids seeded from the same template were under-counted; node usage now matches what the grid list has always shown.
- Fixed diagnostics time windows being read as wall-clock time rather than being converted, which could have served data from the wrong period for a request sent with a time-zone offset.

**Known Issues:**

- Time travel remains unavailable while replay is being reworked.

### Renamed to DeepCube <small>August 7, 2026</small> { id="renamed-to-deepcube" }

**Introduction:**

IAPM Web is now **DeepCube™ Web**. This is a name change only. Your account, your grids, your API keys, and your telemetry are unchanged, and no action is needed on your part.

Entries below this one keep the name they shipped under, so the record stays accurate.

### 3.172.3 <small>July 22, 2026</small> { id="3.172.3" }

**Introduction:**

This release rolls up everything since 3.169.0. Most of the work is behind the scenes (grid tier-policy redesign, secret management, health checks, and job-scheduler hardening), with a handful of visible changes around billing accuracy, onboarding, and a much faster grid list.

**Improvements:**

- **Faster Grid List**: The grid list could take 8 to 13 seconds to load; it is now indexed and loads quickly.
- **Grids Re-Tier on Plan Change**: Changing your plan now re-tiers your grids to match, regardless of who owns the grid.

**Bug Fixes:**

- Fixed onboarding so it is idempotent: interrupting or retrying quick-start signup no longer creates duplicate Stripe subscriptions, and the ZIP entry step is smoother.
- Fixed expired assistant seats being billed: seats past their valid-until date are no longer counted toward your assistant seat charge.
- Fixed the self-serve data-boundary picker so it only lists boundaries that are in rotation.

### 3.169.0 <small>June 29, 2026</small> { id="3.169.0" }

**Introduction:**

This release rolls up everything since 3.141.0. Most of the work is behind the scenes (more accurate usage metering, billing, and storage accounting), but a few changes are visible: you can now choose Tessa's voice from your account, see your own personal usage, and the Energy page shows when your AI energy recharges.

**New Features:**

- **Assistant Voice Preference**: The Account page now has a working voice picker so you can choose Tessa's voice, saved as a personal preference in your account.
- **Personal Usage View**: The Energy page now includes your own home and personal usage, not just grid usage, with your home space flagged.

**Improvements:**

- The Energy detail panel now shows a "Recharges in …" countdown when your AI energy is replenishing, so you can see when it will recover.
- More accurate usage metering across grids, including correct per-grid node counts and more precise billing.

**Bug Fixes:**

- Fixed a 403 error that prevented users from selecting their own assistant voice.
- Fixed grid node counts that always displayed as 1 regardless of how many nodes reported.
- Fixed an issue where some usage averages were silently not billed due to a precision limit.

### 3.141.0 <small>May 6, 2026</small> { id="3.141.0" }

**Introduction:**

Stage 2 of the personal subscription enablement, with smoother subscription cancellation and a build pipeline that's ready to publish updates more reliably.

**Improvements:**

- Cleaner subscription cancellation flow with extracted lifecycle handling, so cancellations and reactivations leave a consistent account state.
- Pipeline and template updates so subscription tag and publish builds stay green.

**Bug Fixes:**

- Fixed discount template bindings on the subscription confirmation page that broke after the subscription model update.

---

### 3.140.0 <small>May 5, 2026</small> { id="3.140.0" }

**Introduction:**

This release rolls out the Personal Product License model end to end. Tessa is now its own purchasable subscription on the personal plan, the Portal grows admin tools to manage seats and attestations across a tenant, and the energy bar surfaces your tier and energy source so you always know which usage pool a request is drawing from.

**New Features:**

- **Personal Product License Model**: Tessa Personal is now a first-class subscription with a published catalog, signup gating, and proper graduated tiered pricing on the energy plan.
- **Admin Seat Management**: New Portal admin pages for assigning, revoking, and attesting seats across a tenant, with role-based authorization guards.
- **Tier and Energy Source on the Energy Bar**: The Usage page energy bar now shows your current tier and which energy source a request was billed against, so personal vs grid usage is no longer ambiguous.

**Improvements:**

- Subscription catalog is published from a single source-of-truth definition, with availability gates so signup-only and inquire-only SKUs are surfaced consistently across the Portal and pricing page.
- Removed legacy bypass paths in the grid and space flows so usage is properly metered for every request.
- More accurate billing on the first day of the month, with running-cycle-average metering for grids and the Tessa assistant.
- Fixed token-window naming consistency across the SPA and SDK.
- Hardened CI so subscription pipelines stay reliable across SDK and snapshot updates.

**Bug Fixes:**

- Fixed a long-running storage meter job error that masked failures in usage rollups.
- Fixed assorted snapshot drift across the Portal admin and pricing surfaces.

---

### 3.132.0 <small>April 5, 2026</small> { id="3.132.0" }

**Introduction:**

This patch keeps Tessa's memory intact across multi-step tool conversations, so follow-up questions no longer lose the context of earlier actions.

**Bug Fixes:**

- Fixed Tessa losing file and tool context between conversation turns when using server-side tools. Follow-up questions about previously inspected data now work correctly.

---

### 3.131.0 <small>April 2, 2026</small> { id="3.131.0" }

**Introduction:**

This release gives Tessa smarter diagnostics, redesigns the energy dashboard with per-grid visibility, and adds the ability to send images to Tessa for visual analysis.

**New Features:**

- **Smarter Diagnostics**: Tessa can now fetch correlated performance data and alert summaries in a single query for faster troubleshooting.
- **Energy Dashboard Redesign**: See energy usage per grid, per tenant, and per tier with source labels and breakdown charts.
- **Vision Support**: Send screenshots and images to Tessa for visual analysis alongside your telemetry data.

**Improvements:**

- Updated pricing page to reflect current subscription features.
- Improved trace summaries with stage-level aggregation.

**Bug Fixes:**

- Fixed trace stage display for certain span types.
- Fixed energy calculations on the first of the month.

---

### 3.110.0 <small>March 17, 2026</small> { id="3.110.0" }

**Introduction:**

This release delivers faster trace and log queries through an upgraded storage backend, aligns all terminology with OpenTelemetry standards, and adds a secure gateway for AI assistant communication.

**New Features:**

- **Faster Telemetry Queries**: Upgraded storage backend for significantly faster trace and log searches with improved filtering.
- **Secure AI Gateway**: Dedicated secure channel for AI assistant communication with token-based authentication.

**Improvements:**

- Terminology updated to align with OpenTelemetry standards throughout the application.
- Health check improvements across all services.
- Security hardening for API endpoints.

**Bug Fixes:**

- Fixed occasional phantom spans appearing in trace views.
- Fixed grid template display after storage migration.

---

### 3.90.0 <small>February 25, 2026</small> { id="3.90.0" }

**Introduction:**

This release introduces the AI Assistant with real-time chat, an invitation and permission system for team collaboration, a token and energy system for usage management, and Personal Access Token support.

**New Features:**

- **AI Assistant Chat**: Integrated AI assistant with streaming chat and voice support.
- **Energy System**: Energy bar UI showing AI assistant usage with tier-aware capability levels.
- **Invitation System**: Magic-link invitation flow with role descriptions and a guest role for external collaborators.
- **Permission System**: Role-based permission management with owner authorization guards.
- **Personal Access Tokens**: PAT creation and rotation with scope validation and expiration enforcement.
- **Achievements**: Achievement badges with Coming Soon ribbons and a completed filter.
- **GitHub Login**: GitHub is now available as a login option in the Portal.
- **Welcome Email**: Automated welcome email on first login.
- **Demo Grid Selector**: Quick-access demo grid dropdown.
- **Grid Templates**: Subscription-based AI limits via grid templates.

**Improvements:**

- Guest access on public grids.
- Grid delete now uses deferred cleanup for safer removal.
- Rate limiting for API endpoints.

**Bug Fixes:**

- Fixed default role in invitation creation from "member" to "user".
- Fixed energy fallback on the `/me` endpoint.

---

### 3.82.0 <small>January 25, 2026</small> { id="3.82.0" }

**Introduction:**

This release introduces new account management features, a usage dashboard, and significant navigation improvements for a more intuitive user experience.

**New Features:**

- **Usage Dashboard**: New dashboard with sparkbox visualizations showing your telemetry usage at a glance.
- **Grid Limits UI**: View your subscription limits with interactive sparkline charts.
- **Account Page**: New dedicated account management page in the Profile section.
- **Welcome Modal**: New onboarding experience for first-time users with guided setup.
- **Portal App**: Standalone portal application with static hosting for improved performance.

**Improvements:**

- **Navigation Redesign**: New three-layout architecture for improved usability and discoverability.
- **Dark Theme Default**: Dark theme is now the default, with improved landing page styling.
- Updated Portal with IAPM branding and refined dark theme styling.
- AI usage limits now displayed based on your subscription tier.
- Improved welcome modal and empty state onboarding UX.
- Disabled buttons are now more visually obvious in dark mode.
- Improved confirmation dialog layout.

**Bug Fixes:**

- Fixed Quick Start wizard stepper checkmarks and Final checks content.
- Fixed dark mode sparkbox styling for usage dashboard.

### 3.71.1 <small>December 9, 2025</small> { id="3.71.1" }

**Introduction:**

This release delivers a major dashboard overhaul and significant improvements to trace visualization, with new ways to explore span details and service dependencies.

**New Features:**

- **Span View Tab**: Waterfall timeline visualization for detailed span analysis within traces.
- **Network Graph Tab**: Interactive service dependency visualization for trace analysis.
- **Nested Span Tags**: Collapsible tree view for exploring hierarchical span tag data.

**Improvements:**

- Major dashboard redesign with improved layout and tiles.
- Renamed Immersive APM to **IAPM** throughout the application.
- Enhanced dark/light theme support across all views.
- Improved flame graph sizing and span visibility.

**Bug Fixes:**

- Fixed sidebar styling issues in dark and light themes.
- Fixed notification dropdown layout.

### 3.60.0 <small>May 21, 2025</small> { id="3.60.0" }

**Introduction:**

This release improves the login experience, adds promo code support for billing, and includes performance improvements throughout.

**Improvements:**

- Improved landing page login flow.
- Added promo code and coupon support for billing.
- General performance improvements.

**Bug Fixes:**

- Fixed credit card expiration validation for cards expiring in the current month.

---

### 3.44.0 <small>December 28, 2024</small> { id="3.44.0" }

**Introduction:**

Infrastructure and platform improvements.

**Improvements:**

- Backend platform upgrade for improved performance and compatibility.

---

### 3.34.1 <small>September 16, 2024</small> { id="3.34.1" }

- Fixed bug: Fixes to time picker

### 3.34.0 <small>September 15, 2024</small> { id="3.34.0" }

- Re-organized products on embeddable pages.

### 3.33.0 <small>Aug 23, 2024</small> { id="3.33.0" }

- OData endpoint removal

### 3.32.0 <small>Aug 21, 2024</small> { id="3.32.0" }

- Metered billing improvements

### 3.31.0 <small>Aug 9, 2024</small> { id="3.31.0" }

- Affiliate network wire up

### 3.30.0 <small>Aug 6, 2024</small> { id="3.30.0" }

- Angular 18 upgrade

### 3.25.0 <small>July 2, 2024</small> { id="3.25.0" }

- Add the ability to show the demo IAPM grid for all accounts.

