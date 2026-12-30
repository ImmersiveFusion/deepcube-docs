---
title: Work in an investigation
description: "Open an investigation in DeepCube&trade;, rule services out or confirm the cause where you stand, and pick up where you left off."
diataxis: how-to
tags: [how-to, investigations, grid, tessa]
---

# Work in an investigation

This guide shows how to open an investigation in DeepCube, rule on the nodes you visit, and pick it up again later.

## Prerequisites

- You are signed in and in a grid.
- To record a ruling, your role on the grid lets you make rulings. See [Who can rule things out](../../Web/Guides/Investigations.md#who-can-rule-things-out).

## Open an investigation

1. **Click Investigations** on the right of the screen, or press `I` when you are not typing. If no investigation is open, the chat opens and lists the ones on this grid.

    If one is already open, type `/investigations` in the chat to see the list.
2. **Type `/investigations use <n>`** in the chat, where `<n>` is the number in the list. For example, `/investigations use 2` opens number 2.

    If the one you need is not there, type `/investigations new Checkout is slow` to create an investigation called "Checkout is slow" and open it.

The investigation panel opens. On a node, it shows the node's name and the ruling buttons. Anywhere else, it is a small panel with the investigation's name and **Leave investigation**.

## Rule on a node

1. **Click the node** to go to it. The panel moves there with you.
2. **Write what you saw** in **Why**. You can leave it empty to rule a node out, but not to confirm a cause. Finish before you click another node: your text is cleared when the panel moves.
3. **Choose Rule out… or Confirm as cause….** A card shows the node, the investigation and your reason.
4. **Choose Allow** to record the ruling under your name, or **Deny** to record nothing.

**Verification:** after **Allow**, the panel shrinks to the small one, the chat says what you ruled, and the nameplate of a node you ruled out starts with **Ruled out**. The marks belong to the open investigation, so they change when you open another and go when you leave.

A ruling covers the investigation's time range. If the investigation has none, it covers the last 15 minutes.

To take a ruling back or correct it, use [DeepCube Web](../../Web/Guides/Investigations.md#withdraw-reinstate-or-correct-a-rule-out).

## Close the panel or leave

| To | Do this |
|----|---------|
| Close the panel and stay in the investigation | Click the **X**, click the same node again, or press `Escape` when you are not typing. The panel returns at the next node you go to, or when you press `I`. |
| Leave the investigation | Choose **Leave investigation**. Nothing in it changes, and you can open it again. |

When you walk away from a node, the panel shrinks to the small one until you reach another.

## Pick up where you left off

**Enter the grid again.** DeepCube takes you back to the platform you were on. If you had not left the investigation, it opens again too, with the panel on that node. Wait where you are until DeepCube moves you. If you walk off first, it leaves you where you are.

Then, if you want to:

- **To catch up,** ask Tessa, the AI assistant, "What have we ruled out, and where was I?" She knows which investigation you have open.
- **To return to the platform you were on before this one,** ask Tessa "Take me back".

## Common problems

| Symptom | Likely cause | Fix |
|---|---|---|
| **Confirm as cause…** is off, and the panel says "Needs a reason" | **Why** is empty | Write what you saw. |
| A ruling button is off and reads **Ruled out** or **Confirmed cause** | That ruling is already recorded on this node in this investigation | Nothing to do. The line under the node's name says who made it and when. |
| **Allow** does not respond at first | It stays off for one second after the card appears | Wait a second, then choose it. |
| The card closed by itself | It waits two minutes for an answer | Nothing was recorded. Choose the ruling again. |
| The chat says you do not have permission to rule | Your role on the grid does not let you make rulings | See [Who can rule things out](../../Web/Guides/Investigations.md#who-can-rule-things-out). |
| The chat says the ruling could not be recorded just now | DeepCube could not tell whether it was saved | Type `/rulings`. Rule again only if it is not listed. |
| You entered the grid but were not taken back to your platform | You walked off first, or the platform is no longer on the grid | If the node is still there, click it to go to it. |
| A colleague's ruling is not marked yet | Rulings made by others can take about a minute to appear | Wait, or type `/rulings` to read them now. |

## Related

- **For every investigation command:** see [Tessa commands and runtime](../Reference/assistant-commands.md#investigation-commands).
- **For the same investigation in your browser:** see [Investigations in DeepCube Web](../../Web/Guides/Investigations.md).
- **For the keys:** see [Navigation & Controls](../Guides/Navigation/index.md).
