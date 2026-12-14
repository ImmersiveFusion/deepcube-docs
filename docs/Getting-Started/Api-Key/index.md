# API Keys

{!template/subscription-management.mdp!}

{!template/subscription-required.mdp!}

API keys authenticate your application's telemetry data with DeepCube. Each grid has its own unique API key.

## Getting Your API Key

1. Sign in at [web.deepcube.ai](https://web.deepcube.ai){ target="_blank" }, open **Settings**, then **Grids**
2. Choose **Instrument** on your grid
3. Copy your API key from the **API key** step. If the grid has no key yet, choose **Generate key** first

## API Key Properties

| Property | Description |
|----------|-------------|
| **Scope** | One API key per grid |
| **Format** | UUID string |
| **Header** | `api-key` |
| **Endpoint** | `https://otlp.deepcube.ai:443` |
| **Protocol** | gRPC only. OTLP over HTTP is not accepted |

!!! warning "One Grid Per Application"
    Each grid has its own API key, and everything sent with that key lands in that grid. Give each application its own grid: sending several applications with one key mixes their telemetry together, making it difficult to analyze.

## Using Your API Key

Configure your OpenTelemetry exporter with your API key:

| Setting | Value |
|---------|-------|
| **Endpoint** | `https://otlp.deepcube.ai:443` |
| **Protocol** | `grpc` (`OTEL_EXPORTER_OTLP_PROTOCOL=grpc`) |
| **Header** | `api-key: YOUR-API-KEY` |

Many OpenTelemetry SDKs default to OTLP over HTTP, which DeepCube does not accept. [Exporter setting by SDK](../../Instrument/index.md#exporter-setting-by-sdk) gives the setting for each language.

See [Instrument Your Application](../../Instrument/index.md) for language-specific examples.

## Security Best Practices

| Practice | Description |
|----------|-------------|
| **Don't commit to source control** | Use environment variables or secrets management |
| **Delete a leaked key** | See [Rotating and Deleting API Keys](#rotating-and-deleting-api-keys) |
| **Use separate keys per environment** | Different keys for dev, staging, production |

## Rotating and Deleting API Keys

Both actions are on the grid's **Instrument** page, in the **API key** step.

| Action | What happens | Use it when |
|--------|--------------|-------------|
| **Rotate key** | The key stays the same, and apps using it keep sending | The key has expired. Rotating it lets the grid accept telemetry from it again |
| **Delete key** | Apps using the key stop sending telemetry to this grid. To send again, generate a new key and update them. Only a grid owner can delete a key | The key may have leaked |

If a key may have leaked:

1. Choose **Delete key**, and confirm
2. Choose **Generate key** to create a new one
3. Update your application configuration with the new key
4. Deploy the change promptly: until you do, the grid accepts no telemetry from those applications

## Next Steps

[Instrument Your Application :material-arrow-right:](../../Instrument/index.md){ .md-button .md-button--primary }
[View Best Practices :material-book-open:](../Best-Practices/index.md){ .md-button }
