---
diataxis: tutorial
---

# Guided Tour

This tutorial walks you through what DeepCube can do, without touching a single line of code. It takes about 15 minutes and covers both a demo grid and Shoebox.

---

## Part 1 - Explore a Demo Grid

A demo grid is the fastest way to see DeepCube in action. It streams live telemetry from a realistic service topology, so there is nothing to run on your machine.

### Step 1: Launch DeepCube

Open DeepCube. If you haven't installed it yet, see the [installation guide](../../DC/3D/Guides/Installation/index.md).

### Step 2: Select a Demo Grid

In the **grid picker**, select a demo grid. Within a few seconds, its services begin appearing on the Grid.

### Step 3: Look Around the Grid

You're now standing on a live Grid populated with interconnected demo services. Take a moment to get oriented:

- **Services appear as blocks** on the Grid surface, arranged by their relationships
- **Connections between services** show how requests flow through the system
- **Color and activity indicators** reflect the health and traffic volume of each service

Use your mouse or controller to move around. Zoom in on a service to see more detail, or zoom out to see the full topology.

### Step 4: Switch Between Views

DeepCube offers multiple ways to visualize the same data:

| View | Shortcut | What it shows |
| --- | --- | --- |
| **Grid** | ++m++ | Services as blocks on the 3D platform surface |
| **Graph** | ++n++ | Services as nodes in a dependency graph |

Press ++n++ to switch to the **service graph**. Notice how the same services are now displayed as a network diagram showing dependencies. Press ++m++ to return to the grid.

### Step 5: Talk to Tessa

Tessa is DeepCube's AI Assistant. Open the Tessa panel and try asking questions about the demo data:

- *"What services are running?"*
- *"Show me the slowest endpoints"*
- *"Are there any errors?"*
- *"Which service has the most dependencies?"*

Tessa works with demo data the same way she works with production data, so this is a great time to get familiar with what she can do.

### Step 6: Enter the Diagnostics cube

Press ++m++ for the Traces & Logs Camera View, click a trace cube to port down onto the grid, then click the rhombus on a Trace Aggregate Block to zoom into the **Diagnostics cube**. This is where you can inspect a single trace, read its span waterfall, and understand exactly what happened during a request.

Inside the Diagnostics cube:

- The **span waterfall** (north wall) shows the full journey of the request, each bar a span, its length the span's duration
- The **logs wall** (west wall) shows the trace's logs, colored by level, text readable
- **Error indicators** highlight where things went wrong (if any)

!!! success "Checkpoint"
    You've now seen the three core views of DeepCube: the Grid, the Graph, and the Diagnostics cube. Every feature you just used works the same way with real production data.

---

## Part 2 - Break Something on Purpose

Now that you know how to navigate DeepCube, it's time to break things on purpose. Shoebox turns a diagram of a system into real telemetry, and lets you mark any call in it as broken.

### Step 1: Open Shoebox

Go to [shoebox.deepcube.ai](https://shoebox.deepcube.ai){ target="_blank" } in your browser. No signup is required. The example **Fails one run in five** is already loaded: five workers, and only the third is broken.

### Step 2: Fire a Few Requests

Press the play button (**Fire one request**) three times. Each run shows its span count, its failed count and its trace id. Runs 1 and 2 show `failed 0`; run 3 shows `failed 1`.

Switch to DeepCube and open the Shoebox grid from the grid picker, with the same free account. Your runs appear on the grid.

### Step 3: Break a Call Yourself

!!! warning "Use made-up names"
    The hosted Shoebox sends every visitor's runs to the same place. Use made-up service names, never real ones.

Back in Shoebox, replace the whole diagram in the editor with these two lines. They draw an Orders API that calls a database, and break that call, with a reason:

```
flowchart LR
  api[Orders API] -->|broken: wrong table| db[(SQL Server)]
```

Fire one request. Every run through that call now fails, and Shoebox records the reason you wrote with the failure.

In DeepCube, open the new trace in the Diagnostics cube: the failing span carries the error.

### Step 4: Ask Tessa What Happened

Open Tessa and ask:

- *"What went wrong?"*
- *"Which service failed first?"*
- *"What's the root cause?"*

Tessa reads the telemetry and helps you trace the problem back to its source, the way you would use her during a real incident.

!!! success "Checkpoint"
    You've now seen DeepCube show a healthy run and a failing one, and found the cause. Everything you just did works the same way with your own instrumented applications.

---

## Part 3 - What to Try Next

You've covered the basics. Here are some ideas to go deeper before connecting your own applications.

### Experiments to Try

- [ ] **Compare views during a failure** - Toggle between Grid (++m++) and Graph (++n++) while a call is broken to see which view reveals the problem fastest
- [ ] **Race Tessa** - Break a call in Shoebox and try to find the root cause before Tessa does
- [ ] **Break one instance** - Replace the diagram with `api[Orders API] -->|broken on #2| w[Worker x3]` under `flowchart LR`. `x3` gives the worker three replicas and only the second is broken: fire several runs and find which fail and why
- [ ] **Dependency mapping** - Use the service graph to map out all service dependencies, then predict what will happen when you break a specific call

### Keep Going

When you're ready to move beyond the demo grids:

[Instrument Your Application :material-arrow-right:](../../Instrument/index.md){ .md-button .md-button--primary }
[Explore DeepCube Features :material-cube-outline:](../../DC/3D/index.md){ .md-button }
[Browse Tutorials :material-map:](../../DC/3D/Tutorials/index.md){ .md-button }
