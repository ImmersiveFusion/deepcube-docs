# DeepCube Web Features

{!template/subscription-required.mdp!}

DeepCube Web provides browser-based access to your application telemetry at [portal.deepcube.ai](https://portal.deepcube.ai){ target="_blank" }. The following features are available across all supported browsers.

Tessa, the AI Assistant, is not part of DeepCube Web. She is in the [DeepCube desktop app](../../3D/Overview/ai-assistant.md) and [DeepCube Studio](../../Studio/index.md).

## Observability

| Feature | Description |
|---------|-------------|
| **[Dashboard](#dashboard)** | Health scores, throughput, latency percentiles (P50/P95/P99), and error rates at a glance |
| **[Trace Analysis](#trace-analysis)** | Waterfall, flame graph, and network graph views with detailed span inspection |
| **[Log Search](#log-search)** | Full-text log search with structured filtering |
| **[Snapshot](snapshot.md)** | Which services sent traces at the end of the selected time range, beside the summary charts |

## Platform Management

| Feature | Description |
|---------|-------------|
| **[Grid Management](#grid-management)** | Create, configure, and organize telemetry data containers |
| **[API Keys](#api-keys)** | Generate and rotate credentials for instrumentation endpoints |
| **[Personal Access Tokens](#personal-access-tokens)** | Scoped tokens with configurable expiration for API access |

## Account and Team

| Feature | Description |
|---------|-------------|
| **[Account Management](#account-management)** | Tenant configuration, billing profiles, and subscription management |
| **[Invitation System](#invitation-system)** | Magic-link invitations with role assignment (owner, member, user, guest) |
| **[Permissions](#permissions)** | Role-based access control across grids and account resources |
| **[Energy System](#energy-system)** | Track AI usage quotas per tier with per-grid and per-tenant breakdowns |

## Personalization

| Feature | Description |
|---------|-------------|
| **[Themes](#themes)** | Dark and light theme support across all components |
| **[Achievement Badges](#achievement-badges)** | Earn badges for platform milestones |
| **[GitHub Login](#authentication)** | Sign in with GitHub alongside Entra ID and local accounts |

---

## Feature Details

### Dashboard

The dashboard provides a real-time overview of application health. Key metrics include:

- **Health Score** - Composite score reflecting overall application status
- **Throughput** - Request volume over time
- **Latency** - Response time percentiles (P50, P95, P99)
- **Error Rate** - Percentage of failed requests

### Trace Analysis

Investigate distributed traces through multiple visualization modes:

- **Waterfall View** - Span timeline showing request flow and duration
- **Flame Graph** - Hierarchical view of execution time by service and operation
- **Network Graph** - Interactive service dependency map
- **Span Details** - Inspect individual span attributes, tags, and nested metadata

```mermaid
graph LR
    A[Select Trace] --> B{Choose View}
    B --> C[Waterfall]
    B --> D[Flame Graph]
    B --> E[Network Graph]
    C --> F[Span Details]
    D --> F
    E --> F
```

### Log Search

Search and filter logs with support for:

- Full-text search across log messages
- Structured field filtering (severity, service, timestamp)
- Correlation with traces and spans

### Grid Management

Grids are telemetry data containers that organize your observability data. From the portal you can:

- Create and name new grids
- Configure data retention and ingestion settings
- Organize grids by team, environment, or application

### API Keys

API keys authenticate your instrumentation endpoints against DeepCube. Manage keys from the portal:

- Create keys scoped to specific grids
- Rotate keys without downtime
- Revoke compromised credentials immediately

### Personal Access Tokens

Personal Access Tokens (PATs) provide scoped API access for automation and integrations:

- Define granular permission scopes
- Set expiration dates
- Manage active tokens from your account settings

### Account Management

Manage your organization's DeepCube subscription:

- **Tenants** - Isolated environments for different teams or customers
- **Billing Profiles** - Payment methods and invoicing
- **Subscriptions** - Plan selection, upgrades, and usage tracking

### Invitation System

Invite team members with a streamlined magic-link flow:

```mermaid
graph LR
    A[Send Invitation] --> B[Email with Magic Link]
    B --> C[Recipient Clicks Link]
    C --> D[Account Created or Linked]
    D --> E[Role Assigned]
```

Available roles:

| Role | Grids | API Keys | Team Management | Billing |
|------|:-----:|:--------:|:---------------:|:-------:|
| **Owner** | :material-check: | :material-check: | :material-check: | :material-check: |
| **Member** | :material-check: | :material-check: | :material-check: | |
| **User** | :material-check: | :material-check: | | |
| **Guest** | :material-check: | | | |

### Permissions

Role-based access control governs what each team member can see and do. Permissions are enforced across grids, API keys, account settings, and team management actions.

### Energy System

The energy system tracks AI Assistant usage across your subscription:

- View consumption by grid, tenant, and tier
- Monitor remaining quota for your billing period
- Source labels show which actions consume energy

### Themes

Switch between dark and light themes from your account settings. The selected theme applies across all pages and components.

### Achievement Badges

Earn badges as you reach platform milestones - from creating your first grid to analyzing your first trace.

### Authentication

DeepCube Web supports multiple sign-in methods:

- **Entra ID** (Azure AD) - Enterprise single sign-on
- **GitHub** - Sign in with your GitHub account
- **Local Account** - Email and password

## Next Steps

| Action | Link |
|--------|------|
| Get started with DeepCube Web | [Guides](../Guides/index.md) |
| Check browser support | [Supported Configurations](../Supported-Configurations/index.md) |
| View version history | [Release Notes](../release-notes.md) |
