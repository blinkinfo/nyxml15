# Telegram UX Overhaul Playbook (Production-Grade, End-to-End)

Date: 2026-04-13 (UTC)

This document gives a **complete UX overhaul recommendation** for every user-facing section of the bot: start/menu, status, signals, trades, patterns, demo, redeem, redemptions, settings, ML flows, help, exports, and background alerts.

---

## Quick Chat Blueprint (at-a-glance)

If you need immediate implementation guidance without reading the full doc:

- **Header standard**: `EMOJI + TITLE + STATE` on first line.
- **Body standard**: time + key metric + reasoning + next action.
- **Keyboard standard**: max 2 primary buttons/row, destructive action alone, consistent Back label.
- **Safety standard**: confirmations for live-trading toggles/promotions/resets.
- **Async standard**: queued -> running -> done states with retry path.

---

## 0) Global UX Standards (apply to every message)

### Message structure
1. **Header line**: emoji + title + state badge (`LIVE`, `DEMO`, `PAUSED`, `BLOCKED`).
2. **Primary facts**: slot/time, side, money values.
3. **Decision context**: ML confidence, pattern reason, risk checks.
4. **Action footer**: what happens next + available CTA buttons.

### Emoji dictionary (fixed)
- `✅` success, `⚠️` warning, `❌` failure
- `📈` UP, `📉` DOWN
- `💵` prices/amounts, `💰` P&L, `🏦` bankroll/balance
- `⏰` slot time, `🧠` ML data, `🛡️` safeguards
- `🔁` retry/recover, `📦` redemption, `⚙️` settings

### Typography & spacing
- Use `<b>` for headings and important values.
- Use short bullet lines (`•`) for readability.
- Avoid decorative unicode borders as the primary layout mechanism.
- Keep most cards within ~8–12 lines.

### Interaction guarantees
- Every callback tap gets immediate acknowledgement (`"Updating…"`, `"Running scan…"`).
- Risky actions require explicit confirmation.
- Long tasks use `Queued -> Running -> Done` UX.
- Errors always include retry + safe back action.

---

## 1) /start + Main Menu UX

### Current opportunity
- Welcome copy should be concise, product-accurate, and outcome-oriented.
- Primary actions should be organized by frequency and decision flow.

### Recommended menu IA
Top-level buttons:
1. `📊 Overview`
2. `🎯 Signals`
3. `💹 Trades`
4. `💸 Redeem`
5. `🤖 ML Model`
6. `⚙️ Settings`
7. `❓ Help`

### Visual example
```text
🤖 AUTOPOLY  •  LIVE
BTC 5m Up/Down execution on Polymarket.

Choose a workspace:
• Overview for account + bot health
• Signals/Trades for performance
• Redeem for settled positions
```

---

## 2) /status (Overview) UX

### What to show
- Connection health
- Balance/open positions
- Bot mode (LIVE/DEMO)
- Autotrade + auto-redeem state
- Uptime + last signal summary

### Visual example
```text
📊 OVERVIEW  •  LIVE
✅ Exchange/API: Connected
🏦 Balance: $243.18
📦 Open positions: 3

⚙️ Runtime
• AutoTrade: ON
• Auto-Redeem: ON
• Mode: Fixed $5.00
• Uptime: 9h 12m

🕒 Last signal: 14:20 UTC (UP)
```

---

## 3) /signals UX

### What to show
- Aggregate performance card (WR, streak, counts)
- Recent signal feed (compact rows)
- Filter chips (`10`, `50`, `All`)
- Export CTA (CSV/Excel)

### Visual example
```text
🎯 SIGNALS  •  LAST 50
✅ Win rate: 61.0% (31/50)
🔥 Streak: W4
⏭️ Skips: 18

Recent
• 14:20  📈 UP   @0.47  ✅
• 14:15  📉 DOWN @0.52  ❌
• 14:10  SKIP (no edge)
```

---

## 4) Live signal notifications UX (scheduler)

### Signal fired example
```text
📡 SIGNAL FIRED  •  LIVE
⏰ 14:20–14:25 UTC
📈 Side: UP
💵 Ask: $0.47

🧠 Model
• P(UP): 63.4% (thr 59.0%)
• Edge: +4.4%

Next: attempting FOK order…
```

### No-signal example
```text
⏭️ NO SIGNAL  •  LIVE
⏰ 14:25–14:30 UTC

🧠 Output
• UP: 56.2% (short -2.8%)
• DOWN: 41.3% (disabled)

Result: criteria not met.
```

---

## 5) /trades UX

### What to show
- Realized P&L summary
- Win rate and deployed capital
- Recent trades with quick context

### Visual example
```text
💹 TRADES  •  LAST 50
💰 Net P&L: +$14.82
✅ Win rate: 62.0%
💵 Capital deployed: $250.00

Recent
• 14:20  📈 UP  entry 0.47  +$1.13
• 14:15  📉 DOWN entry 0.52  -$1.00
```

---

## 6) Trade resolution notifications UX

### Win example
```text
✅ TRADE RESULT  •  WIN
⏰ 14:20–14:25 UTC
📈 Side: UP
💵 Entry: $0.47
💰 P&L: +$1.13
```

### Loss example
```text
❌ TRADE RESULT  •  LOSS
⏰ 14:15–14:20 UTC
📉 Side: DOWN
💵 Entry: $0.52
💰 P&L: -$1.00
```

---

## 7) /patterns UX

### What to show
- Best/worst patterns by WR and sample size
- Confidence guardrails (minimum sample)
- Export button

### Visual example
```text
🧩 PATTERN PERFORMANCE  •  ALL TIME
Top
• DDDUDDD  WR 68.4%  n=57
• DUDDDDD  WR 66.1%  n=62

Watchlist (low sample)
• UDUUUUD  WR 75.0%  n=8 ⚠️
```

---

## 8) /demo UX

### What to show
- Demo ON/OFF status badge
- Bankroll, P&L, and recent simulated trades
- Reset confirmation flow

### Visual example
```text
🧪 DEMO DASHBOARD  •  DEMO
🏦 Bankroll: $1,132.40
💰 Net P&L: +$132.40
✅ Win rate: 59.0%

Recent demo trades
• 14:20  📈 +$1.13
• 14:15  📉 -$1.00
```

---

## 9) /redeem UX (critical money flow)

### Step UX
1. Dry-run scan preview
2. Explicit confirm modal
3. Execution result with per-condition outcomes

### Preview example
```text
💸 REDEEM PREVIEW
Wallet: 0xABCD…1234

Found 3 redeemable markets:
• BTC 14:20 slot  est +$3.22
• BTC 14:25 slot  est +$1.18
• BTC 14:30 slot  est +$0.94

Proceed to redeem all?
```

### Result example
```text
✅ REDEEM COMPLETE
Processed: 3 markets
Success: 3
Failed: 0

Total redeemed: $5.34
```

---

## 10) /redemptions UX

### What to show
- Lifetime redeemed total
- Success rate and last 10 events
- Quick links to retry failed items (if any)

### Visual example
```text
📜 REDEMPTION HISTORY
💵 Total redeemed: $428.12
✅ Success rate: 98.7%

Recent
• 2026-04-13 14:30  +$1.18
• 2026-04-13 14:25  +$3.22
```

---

## 11) /settings UX (split into professional submenus)

### 11.1 Execution
- AutoTrade ON/OFF
- Trade mode Fixed/Pct
- Trade amount or trade pct

```text
⚙️ EXECUTION SETTINGS
🤖 AutoTrade: ON
📏 Mode: Fixed
💵 Amount: $5.00
```

### 11.2 Risk & Limits
- Slot cutoff seconds
- FOK retry limits
- Blocked trade hours
- Invert trades toggle (if used)

```text
🛡️ RISK & LIMITS
⏱️ Slot cutoff: 30s
🔁 Max retries: 3
🕒 Blocked hours (UTC): 03,17
```

### 11.3 Demo
- Demo ON/OFF
- Bankroll set/reset with confirmation

```text
🧪 DEMO SETTINGS
Status: ON
🏦 Bankroll: $1,132.40
```

### 11.4 ML
- UP/DOWN thresholds
- DOWN enable override status
- Retrain + promote actions

```text
🧠 ML SETTINGS
UP threshold: 59.0%
DOWN threshold: 59.0%
DOWN enabled: NO
```

### 11.5 Notifications
- Signal alerts ON/OFF
- Result alerts ON/OFF
- Quiet hours

```text
🔔 NOTIFICATIONS
Signals: ON
Trade results: ON
Quiet hours: OFF
```

---

## 12) ML lifecycle UX (/model_status, /model_compare, /retrain, /promote)

### /model_status example
```text
🤖 MODEL STATUS
Current: model_2026_04_12
Threshold UP: 59.0%
Threshold DOWN: 59.0%

Holdout
• WR: 61.8%
• Trades/day: 47.2
```

### /model_compare example
```text
📊 MODEL COMPARE
Current WR: 61.8%
Candidate WR: 63.1%  (+1.3%)

Gate check
• UP gate: PASS ✅
• DOWN gate: FAIL ⚠️
```

### Retrain states example
```text
🔁 RETRAIN QUEUED
Job accepted. Starting shortly.
```

```text
🧠 RETRAIN RUNNING
Stage: feature build (2/4)
Elapsed: 01:42
```

```text
✅ RETRAIN COMPLETE
Candidate WR: 63.1%
Action: review compare / promote.
```

---

## 13) /help UX

### What to improve
- Keep it short, task-oriented, and link-like.
- Group commands by user goals, not technical categories.

### Visual example
```text
❓ HELP
Quick actions
• /status — account + bot health
• /signals — signal analytics
• /trades — P&L analytics
• /redeem — redeem settled positions
• /settings — execution/risk/demo/ml controls
```

---

## 14) Exports UX (CSV/Excel)

### Better feedback
- Acknowledge export request immediately.
- Confirm completion with row count and filter context.

### Visual example
```text
📤 EXPORT READY
Type: Signals CSV
Scope: Last 50
Rows: 50
```

---

## 15) Error UX (global template)

Use one standard error format:

```text
❌ ACTION FAILED
What failed: redeem scan
Likely cause: RPC timeout
Impact: no funds moved

Try again now or check endpoint settings.
```

Buttons: `🔁 Retry` | `📊 Status` | `🔙 Back`

---

## 16) Keyboard UX patterns (all sections)

- Keep max 2 primary buttons per row for thumb comfort.
- Put destructive actions alone on bottom row.
- Keep `Back` consistently in final row.
- Use same labels in all contexts (`Back to Menu`, not mixed `Menu/Back/Home`).

---

## 17) Copy quality checklist (release gate)

- Consistent timeframe wording (5m throughout).
- Consistent capitalization and punctuation.
- No ambiguous abbreviations without context.
- All monetary values fixed to 2 decimals.
- All timestamps include UTC.

---

## 18) Rollout sequence (fast + safe)

### Phase 1 (high visibility)
- Start, status, signal/no-signal, trade result, error template.

### Phase 2 (control surfaces)
- Settings split, confirmations, keyboard normalization.

### Phase 3 (advanced)
- ML lifecycle polish, export UX, telemetry and A/B message tuning.

---

## 19) Final production acceptance criteria

- Every section has consistent header/body/footer format.
- Zero visually broken cards on iOS/Android/Desktop Telegram.
- Every risky action has explicit confirmation.
- Every long task has progress states.
- Top 5 workflows are doable in <=2 taps from menu.
