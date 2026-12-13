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

!!! warning "One API Key Per Application"
    Each application grid must have its own unique API key. Using the same key for multiple applications will mix telemetry data together, making it difficult to analyze.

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
| **Delete a leaked key** | If a key may have leaked, delete it and generate a new one |
| **Use separate keys per environment** | Different keys for dev, staging, production |

## Rotating and Deleting API Keys

Both actions are on the grid's **Instrument** page, in the **API key** step.

| Action | What happens | Use it when |
|--------|--------------|-------------|
| **Rotate key** | The key stays the same, and apps using it keep sending | You want to renew the key without changing your applications |
| **Delete key** | Apps using the key stop sending telemetry to this grid. Only a grid owner can delete a key | The key may have leaked |

If a key may have leaked:

1. Choose **Delete key**, and confirm
2. Choose **Generate key** to create a new one
3. Update your application configuration with the new key
4. Deploy the change

!!! note "Telemetry stops until you deploy"
    After you delete a key, the grid accepts no telemetry from apps that still use it. Deploy the new key promptly to avoid losing data.

## Next Steps

[Instrument Your Application :material-arrow-right:](../../Instrument/index.md){ .md-button .md-button--primary }
[View Best Practices :material-book-open:](../Best-Practices/index.md){ .md-button }
