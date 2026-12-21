---
diataxis: how-to
---

# Demo Grids

This page shows the two ways to explore DeepCube with demo data and no instrumentation of your own. Viewing a demo grid needs a **free account**: no subscription, no payment details, no sales call. The demo grids are always there, and they are not gated behind a conversation with anyone. A demo grid carries sample telemetry, so you can move through a real system in DeepCube without sending any data of your own. You view a demo grid in the DeepCube client, and we recommend **DeepCube**, where a grid renders as a space you move through.

[Download DeepCube :material-download:](../../DC/3D/Guides/Installation/index.md){ .md-button .md-button--primary }

The same demo grids are also viewable in [DeepCube Web](../../DC/Web/index.md) from the browser.

## Two Ways to Explore

| | Always-on demo grids | Shoebox |
| --- | --- | --- |
| **What is it?** | Public demo grids, each fed around the clock by [Snowglobe](https://github.com/ImmersiveFusion/snowglobe){ target="_blank" }, our open-source telemetry generator | A small system you draw as a diagram and break yourself, in the open-source web app at [shoebox.deepcube.ai](https://shoebox.deepcube.ai){ target="_blank" } |
| **Setup** | None, just pick a demo grid in the grid picker | None, it opens in your browser with an example already loaded |
| **Best for** | Learning the 3D interface, navigation, and Tessa | Breaking one call on purpose and seeing exactly what that looks like |
| **Data source** | Live traces, logs and metrics from a simulated system, streaming all the time | One request at a time, fired through a diagram you control |
| **View it in** | DeepCube or DeepCube Web | DeepCube or DeepCube Web |
| **You can break things** | No, each grid tells a fixed story | Yes, mark any call as broken |

!!! tip "Start here"
    New to DeepCube? Start with a **demo grid** to get comfortable with the interface, then move to **Shoebox** to break something yourself. Follow the [Guided Tour](guided-tour.md) for a step-by-step walkthrough of both.

---

## Always-On Demo Grids

The public demo grids are seven always-on [Snowglobe](https://github.com/ImmersiveFusion/snowglobe){ target="_blank" } deployments. Each streams live telemetry from a simulated system and tells one story: a healthy baseline, an AI-native application, an incident, and more. [Where Snowglobe runs](https://github.com/ImmersiveFusion/snowglobe/blob/main/WHERE-SNOWGLOBE-RUNS.md){ target="_blank" } lists all seven. You do not need to install or run Snowglobe to see them. Run it yourself only when you want the same telemetry in your own grid (see [Send your first trace](../your-first-trace.md)).

### How to Use

1. Launch **DeepCube**
2. Open the **grid picker**
3. Select a demo grid
4. Its services appear on the Grid: start exploring

That's it. A free account is all you need, and no API keys or instrumentation of your own.

To watch the demo grids without installing anything, see the live stream at [twitch.tv/deepcubelive](https://www.twitch.tv/deepcubelive){ target="_blank" }.

### What You Get

| Feature | Details |
| --- | --- |
| **Realistic topology** | Multiple interconnected services with dependencies |
| **Live telemetry** | Metrics, traces, and logs generated in real time |
| **Full navigation** | The grid, the service graph, the Diagnostics cube - everything works |
| **Tessa** | Ask the AI Assistant questions about the demo data |

---

## Shoebox

[Shoebox](https://github.com/ImmersiveFusion/shoebox){ target="_blank" } is an open-source web app that turns a diagram of a system into real telemetry, in the standard OpenTelemetry format. You draw the services as a text diagram (Mermaid), mark a call as broken, and fire one request through it.

### How to Use It

!!! warning "Use made-up names"
    The hosted Shoebox sends every visitor's runs to the same place. Use made-up service names, never real ones.

1. Go to [shoebox.deepcube.ai](https://shoebox.deepcube.ai){ target="_blank" }. The example **Fails one run in five** is already loaded: five workers, and only the third is broken.
2. Press the play button (**Fire one request**) a few times. Each run shows its span count, its failed count and its trace id. Run 3 fails.
3. Change the diagram in the editor and fire again. To break a call, add `broken` and a reason to its arrow. For example, this whole diagram is an Orders API whose call to its database always fails:

    ```
    flowchart LR
      api[Orders API] -->|broken: wrong table| db[(SQL Server)]
    ```

4. With your free account, open the Shoebox grid from the grid picker in [DeepCube](../../DC/3D/index.md), or in [DeepCube Web](../../DC/Web/index.md), to see your runs.

In DeepCube, you can also ask Tessa to build a scenario in Shoebox and break it for you.

### What You Can Stage

| In the diagram | What you see |
| --- | --- |
| **A plain call** | A healthy request between two services |
| **A broken call** | That call fails on every run, with the reason you gave |
| **A call broken on one instance** | Only that replica fails, so some runs pass and some fail |
| **A queue nobody reads** | Something is published to a queue and nothing ever reads it |
| **A new revision** | A redeploy: the same service with new instance names |

The [Shoebox reference](https://github.com/ImmersiveFusion/shoebox/blob/main/docs/reference.md){ target="_blank" } has the full diagram syntax.

---

## Next Steps

[Follow the Guided Tour :material-compass:](guided-tour.md){ .md-button .md-button--primary }
[Launch Shoebox :material-flask:](https://shoebox.deepcube.ai){ .md-button target="_blank" }
[Instrument Your Own App :material-arrow-right:](../../Instrument/index.md){ .md-button }
