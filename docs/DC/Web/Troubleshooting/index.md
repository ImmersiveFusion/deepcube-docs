# Troubleshooting DeepCube Web

{!template/subscription-required.mdp!}

Common issues and resolutions for DeepCube Web at [web.deepcube.ai](https://web.deepcube.ai){ target="_blank" }.

## Quick Reference

| Symptom | Jump to |
|---------|---------|
| Cannot log in or authentication errors | [Login Issues](#login-issues) |
| Traces not appearing after instrumentation | [Traces Not Appearing](#traces-not-appearing) |
| Dashboard loads slowly or times out | [Slow Dashboard](#slow-dashboard) |
| API key returns 401 or 403 | [API Key Not Working](#api-key-not-working) |
| Team member did not receive invitation | [Invitation Emails Not Received](#invitation-emails-not-received) |
| Page rendering issues or blank screens | [Browser Compatibility](#browser-compatibility) |
| Instrumentation blocked by CORS policy | [CORS Errors](#cors-errors) |

---

## Login Issues

| Symptom | Cause | Resolution |
|---------|-------|------------|
| "Invalid credentials" error | Incorrect email or password | Reset your password from the login page. If using Entra ID, verify your directory credentials with your IT administrator. |
| Login page does not load | Browser cache or extension conflict | Clear browser cache and cookies, then retry. Disable ad blockers or privacy extensions temporarily. |
| GitHub login fails | GitHub account not linked | Ensure your GitHub email matches your DeepCube account email. If you registered with a different method, link GitHub from your account settings. |
| Redirected back to login after authenticating | Session cookie blocked | Ensure cookies are allowed for `web.deepcube.ai` and for `id.deepcube.ai`, where you sign in. Check that your browser is not in a restrictive privacy mode. |
| "Account not found" after Entra ID login | Tenant not provisioned | Your organization may not have an active DeepCube subscription. Contact your account administrator or [support](https://immersivefusion.com/support). |

!!! tip "Entra ID users"
    If your organization enforces conditional access policies, ensure that `portal.deepcube.ai` is an allowed application in your Entra ID configuration.

---

## Traces Not Appearing

| Symptom | Cause | Resolution |
|---------|-------|------------|
| No traces visible after deploying instrumentation | API key misconfigured | Verify the API key in your instrumentation matches an active key for the target grid. See [API Key setup](../../../Getting-Started/Api-Key/index.md). |
| Traces were visible but stopped appearing | API key expired or deleted | In DeepCube Web, open **Settings**, then **Grids**, and choose **Instrument** on the grid. If the key has expired, choose **Rotate key**. If it was deleted, choose **Generate key** and update your applications. See [API Key setup](../../../Getting-Started/Api-Key/index.md). |
| Traces appear in one grid but not another | Instrumentation pointing to wrong grid | Confirm the grid ID in your exporter configuration matches the grid you are viewing. |
| Partial traces - some spans missing | Sampling or network issues | Check your sampling configuration. Ensure all services can reach the DeepCube ingestion endpoint. |
| Traces appear with significant delay | Ingestion backlog | During high-volume periods, traces may take a few minutes to become searchable. If delays persist beyond 10 minutes, check your network connectivity. |

```mermaid
graph TD
    A[Traces not appearing?] --> B{API key valid?}
    B -->|No| C[Generate new API key]
    B -->|Yes| D{Correct grid?}
    D -->|No| E[Update grid ID in exporter config]
    D -->|Yes| F{Network connectivity?}
    F -->|No| G[Check firewall and proxy rules]
    F -->|Yes| H[Contact support]
```

---

## Slow Dashboard

| Symptom | Cause | Resolution |
|---------|-------|------------|
| Dashboard takes over 10 seconds to load | Large time range selected | Narrow the time range filter. Start with the last 15 or 30 minutes. |
| Metrics charts render slowly | High cardinality data | Reduce the number of series by applying service or operation filters. |
| Browser becomes unresponsive on dashboard | Insufficient client resources | Close other tabs and applications. DeepCube Web performs client-side rendering that benefits from available memory. |
| Dashboard loads but shows stale data | Browser cache serving old responses | Hard-refresh the page (Ctrl+Shift+R / Cmd+Shift+R) to bypass cache. |

!!! note "Recommended approach"
    For best performance, start with a narrow time window and expand as needed. Filtering by specific services or operations before loading the dashboard reduces query time.

---

## API Key Not Working

| Symptom | Cause | Resolution |
|---------|-------|------------|
| 401 Unauthorized response | Invalid or expired API key | In DeepCube Web, open **Settings**, then **Grids**, and choose **Instrument** on the grid to check the key. See [API Key setup](../../../Getting-Started/Api-Key/index.md). |
| 403 Forbidden response | Key does not have access to the target grid | Ensure the API key is scoped to the correct grid. Create a new key if the scope is wrong. |
| Key works in one environment but not another | Different keys per environment | Each environment (dev, staging, production) typically uses its own grid and API key. Verify you are using the correct key for each environment. |
| "Rate limited" response (429) | Too many requests in a short period | Implement backoff and retry logic in your exporter. Check your subscription tier for rate limits. |

---

## Invitation Emails Not Received

| Symptom | Cause | Resolution |
|---------|-------|------------|
| Invitee never received the email | Email filtered to spam/junk | Ask the invitee to check spam and junk folders for an email from DeepCube. |
| Email bounced | Invalid email address | Verify the email address and resend the invitation from the team management page. |
| Invitee received the email but the link expired | Magic link has a time limit | Resend the invitation to generate a fresh magic link. |
| Invitation link shows "invalid or expired" | Link already used or revoked | Each magic link is single-use. If the invitee already clicked it, they should try logging in directly. If the invitation was revoked, resend it. |

!!! tip "Email deliverability"
    If your organization uses strict email filtering, add the DeepCube sending domain to your allowlist. Contact your email administrator for details.

---

## Browser Compatibility

| Symptom | Cause | Resolution |
|---------|-------|------------|
| Blank white page after login | Unsupported browser version | DeepCube Web requires a modern browser. See [Supported Configurations](../Supported-Configurations/index.md) for minimum versions. |
| UI elements misaligned or overlapping | Outdated CSS support | Update your browser to the latest version. |
| Charts or graphs do not render | WebGL or JavaScript disabled | Ensure JavaScript is enabled. Some visualizations require WebGL - verify it is enabled in your browser settings. |
| Features work in Chrome but not Safari | Browser-specific rendering differences | Update Safari to the latest version. If the issue persists, try Chrome or Edge as a workaround and report the issue. |

---

## CORS Errors

CORS (Cross-Origin Resource Sharing) errors occur when your instrumented application attempts to send telemetry from a browser context.

| Symptom | Cause | Resolution |
|---------|-------|------------|
| `Access-Control-Allow-Origin` error in browser console | Browser-based exporter sending directly to DeepCube endpoint | Browser-based (front-end) applications should route telemetry through a backend collector or proxy rather than sending directly to the DeepCube endpoint. |
| CORS error only in production | Different origin in production vs development | Verify that your production domain is configured correctly in your collector setup. |
| Preflight (OPTIONS) request fails | Browser-based exporter sending directly to DeepCube endpoint | DeepCube does not accept telemetry from the browser directly. Route it through a backend OpenTelemetry Collector. |

!!! warning "Browser instrumentation"
    Sending telemetry directly from browser JavaScript to the DeepCube endpoint will trigger CORS errors. Use a backend OpenTelemetry Collector as a relay to avoid this issue.

```mermaid
graph LR
    A[Browser App] -->|Telemetry| B[Backend Collector]
    B -->|Forwarded| C[DeepCube Endpoint]
    A -.->|Blocked by CORS| C
```

---

## Still Need Help?

If your issue is not listed above or the suggested resolution does not work:

1. Check the [Release Notes](../release-notes.md) for known issues in your version
2. Visit [Supported Configurations](../Supported-Configurations/index.md) to verify your setup
3. Contact support at [immersivefusion.com/support](https://immersivefusion.com/support)
