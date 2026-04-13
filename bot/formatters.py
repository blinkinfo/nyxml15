"""Telegram message formatters with a consistent, production-oriented UX style."""

from __future__ import annotations

import html as _html
from typing import Any


def _e(value: object) -> str:
    return _html.escape(str(value))


def _slot(slot_start_str: str, slot_end_str: str) -> str:
    return f"{slot_start_str}-{slot_end_str} UTC"


def _side_emoji(side: str) -> str:
    return "📈" if side == "Up" else "📉"


def _join(lines: list[str]) -> str:
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Live notifications (scheduler)
# ---------------------------------------------------------------------------

def format_signal(
    side: str,
    entry_price: float,
    slot_start_str: str,
    slot_end_str: str,
    pattern: str | None = None,
) -> str:
    lines = [
        "📡 <b>SIGNAL FIRED</b> • LIVE",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"{_side_emoji(side)} Side: <b>{side}</b>",
        f"💵 Ask: <b>${entry_price:.2f}</b>",
    ]
    if pattern:
        lines.append(f"🧩 Pattern: <code>{_e(pattern)}</code>")
    lines.append("Next: evaluating execution guards.")
    return _join(lines)


def format_skip(
    slot_start_str: str,
    slot_end_str: str,
    reason: str = "No pattern match",
    pattern: str | None = None,
) -> str:
    lines = [
        "⏭️ <b>NO SIGNAL</b> • LIVE",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"Reason: {_e(reason)}",
    ]
    if pattern:
        lines.append(f"Observed pattern: <code>{_e(pattern)}</code>")
    return _join(lines)


def format_ml_signal(
    side: str,
    entry_price: float,
    slot_start_str: str,
    slot_end_str: str,
    ml_p_up: float,
    ml_p_down: float,
    ml_up_threshold: float,
    ml_down_threshold: float,
    ml_down_enabled: bool = False,
) -> str:
    if side == "Up":
        win_prob, lose_prob = ml_p_up, ml_p_down
        threshold = ml_up_threshold
    else:
        win_prob, lose_prob = ml_p_down, ml_p_up
        threshold = ml_down_threshold

    edge = (win_prob - threshold) * 100
    thr_display = f"{threshold*100:.1f}%" if not (side == "Down" and not ml_down_enabled) else "disabled"

    return _join([
        "📡 <b>SIGNAL FIRED</b> • LIVE • 🤖 ML",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"{_side_emoji(side)} Side: <b>{side}</b>",
        f"💵 Ask: <b>${entry_price:.2f}</b>",
        "",
        "🧠 Model",
        f"• P(UP): {ml_p_up*100:.1f}%",
        f"• P(DOWN): {ml_p_down*100:.1f}%",
        f"• Selected edge: {edge:+.1f}%",
        f"• Threshold: ≥ {thr_display}",
    ])


def format_ml_skip(
    slot_start_str: str,
    slot_end_str: str,
    ml_p_up: float,
    ml_p_down: float,
    ml_up_threshold: float,
    ml_down_threshold: float,
    ml_down_enabled: bool,
) -> str:
    up_short = (ml_up_threshold - ml_p_up) * 100
    down_short = (ml_down_threshold - ml_p_down) * 100
    down_note = f"short {down_short:+.1f}%" if ml_down_enabled else "disabled"

    return _join([
        "⏭️ <b>NO SIGNAL</b> • LIVE • 🤖 ML",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        "",
        "🧠 Model output",
        f"• UP: {ml_p_up*100:.1f}% (short {up_short:+.1f}%)",
        f"• DOWN: {ml_p_down*100:.1f}% ({down_note})",
        f"• UP threshold: ≥ {ml_up_threshold*100:.1f}%",
        f"• DOWN threshold: ≥ {ml_down_threshold*100:.1f}%",
    ])


def format_signal_resolution(
    is_win: bool,
    side: str,
    entry_price: float,
    slot_start_str: str,
    slot_end_str: str,
) -> str:
    icon = "✅" if is_win else "❌"
    label = "WIN" if is_win else "LOSS"
    result_price = 1.0 if is_win else 0.0
    return _join([
        f"{icon} <b>SIGNAL RESULT</b> • {label}",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"{_side_emoji(side)} Side: {side}",
        f"💵 Entry: ${entry_price:.2f} → ${result_price:.2f}",
    ])


def format_trade_resolution(
    is_win: bool,
    side: str,
    entry_price: float,
    slot_start_str: str,
    slot_end_str: str,
    pnl: float,
) -> str:
    icon = "✅" if is_win else "❌"
    label = "WIN" if is_win else "LOSS"
    sign = "+" if pnl >= 0 else ""
    return _join([
        f"{icon} <b>TRADE RESULT</b> • {label}",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"{_side_emoji(side)} Side: {side}",
        f"💵 Entry: ${entry_price:.2f}",
        f"💰 P&L: {sign}${pnl:.2f}",
    ])


def format_demo_resolution(
    is_win: bool,
    side: str,
    entry_price: float,
    slot_start_str: str,
    slot_end_str: str,
    pnl: float,
    new_bankroll: float,
) -> str:
    icon = "✅" if is_win else "❌"
    label = "WIN" if is_win else "LOSS"
    sign = "+" if pnl >= 0 else ""
    return _join([
        f"{icon} <b>TRADE RESULT</b> • {label} • 🧪 DEMO",
        f"⏰ {_slot(slot_start_str, slot_end_str)}",
        f"{_side_emoji(side)} Side: {side}",
        f"💵 Entry: ${entry_price:.2f}",
        f"💰 P&L: {sign}${pnl:.2f}",
        f"🏦 Bankroll: ${new_bankroll:.2f}",
    ])


def format_trade_filled(
    side: str,
    slot_label: str,
    ask_price: float,
    amount_usdc: float,
    shares: float | None,
    order_id: str | None,
    attempts: int,
) -> str:
    attempt_note = f" (attempt {attempts})" if attempts > 1 else ""
    lines = [
        f"✅ <b>TRADE FILLED</b>{attempt_note}",
        f"⏰ {slot_label}",
        f"{_side_emoji(side)} Side: {side}",
        f"💵 Ask: ${ask_price:.4f}",
        f"💵 Amount: ${amount_usdc:.2f} USDC",
    ]
    if shares is not None:
        lines.append(f"📊 Shares: {shares:.4f}")
    if order_id:
        short_oid = (order_id[:10] + "..." + order_id[-6:]) if len(order_id) > 16 else order_id
        lines.append(f"🧾 Order ID: <code>{_e(short_oid)}</code>")
    return _join(lines)


def format_trade_unmatched(side: str, slot_label: str, attempts: int, reason: str) -> str:
    return _join([
        "❌ <b>TRADE UNMATCHED</b>",
        f"⏰ {slot_label}",
        f"{_side_emoji(side)} Side: {side}",
        f"🔁 Attempts: {attempts}",
        f"Reason: {_e(reason)}",
    ])


def format_trade_aborted(side: str, slot_label: str, reason: str) -> str:
    return _join([
        "⛔ <b>TRADE ABORTED</b>",
        f"⏰ {slot_label}",
        f"{_side_emoji(side)} Side: {side}",
        f"Reason: {_e(reason)}",
    ])


def format_trade_retrying(side: str, slot_label: str, attempt: int, max_attempts: int, reason: str) -> str:
    return (
        f"🔁 <b>Trade retrying</b> {attempt}/{max_attempts} • "
        f"{_side_emoji(side)} {side} • {slot_label} • {_e(reason)}"
    )


# ---------------------------------------------------------------------------
# Redemption formatters
# ---------------------------------------------------------------------------

def format_redeem_preview(results: list[dict]) -> str:
    if not results:
        return _join([
            "💸 <b>REDEEM PREVIEW</b>",
            "No redeemable positions found.",
            "Positions appear after on-chain settlement.",
        ])

    won_count = sum(1 for r in results if r.get("won"))
    lost_count = len(results) - won_count
    lines = [f"💸 <b>REDEEM PREVIEW</b> • {len(results)} position(s)"]
    for i, r in enumerate(results, 1):
        title = _e((r.get("title") or r.get("condition_id", "Unknown"))[:60])
        size = r.get("size", 0)
        label = "✅ WON" if r.get("won") else "❌ LOST"
        lines.append(f"{i}. {label} • {title}")
        lines.append(f"   💵 Size: {size:.4f} shares")
    lines += [
        "",
        f"Summary: won {won_count} • lost {lost_count}",
        "Tap <b>Confirm & Redeem All</b> to execute.",
    ]
    return _join(lines)


def format_redeem_results(results: list[dict]) -> str:
    if not results:
        return _join([
            "✅ <b>REDEEM COMPLETE</b>",
            "No redeemable positions found — nothing to do.",
        ])

    success_count = sum(1 for r in results if r.get("success"))
    fail_count = len(results) - success_count
    lines = [f"✅ <b>REDEEM COMPLETE</b> • success {success_count} • failed {fail_count}"]
    for i, r in enumerate(results, 1):
        title = _e((r.get("title") or r.get("condition_id", "Unknown"))[:55])
        size = r.get("size", 0)
        won = r.get("won", True)
        recovered = f"${size:.2f}" if won else "$0.00"
        if r.get("success"):
            tx = r.get("tx_hash", "")
            short_tx = tx[:10] + "..." + tx[-6:] if tx and len(tx) > 16 else (tx or "N/A")
            gas = r.get("gas_used")
            gas_text = f" • gas {gas:,}" if gas else ""
            lines.append(f"✅ {i}. {title}")
            lines.append(f"   recovered {recovered} • tx <code>{_e(short_tx)}</code>{gas_text}")
        else:
            err = _e((r.get("error") or "unknown error")[:200])
            lines.append(f"❌ {i}. {title}")
            lines.append(f"   Error: {err}")
    return _join(lines)


def format_auto_redeem_notification(results: list[dict]) -> str:
    success = [r for r in results if r.get("success")]
    failed = [r for r in results if not r.get("success")]
    lines = [f"🤖 <b>AUTO-REDEEM COMPLETE</b> • ✅ {len(success)} • ❌ {len(failed)}"]

    for r in success:
        title = _e((r.get("title") or r.get("condition_id", "?"))[:55])
        won = r.get("won", True)
        recovered = f"${r.get('size', 0):.2f}" if won else "$0.00"
        tx = r.get("tx_hash", "")
        short_tx = tx[:10] + "..." + tx[-6:] if tx and len(tx) > 16 else (tx or "N/A")
        lines.append(f"✅ {title} • recovered {recovered} • <code>{_e(short_tx)}</code>")

    for r in failed:
        title = _e((r.get("title") or r.get("condition_id", "?"))[:55])
        err = _e((r.get("error") or "unknown")[:200])
        lines.append(f"❌ {title} • {err}")

    return _join(lines)


def format_error_alert(context: str, error: str, detail: str | None = None) -> str:
    lines = [
        f"❌ <b>ACTION FAILED</b> • {_e(context)}",
        f"What failed: {_e(error[:200])}",
    ]
    if detail:
        short_detail = detail[-600:] if len(detail) > 600 else detail
        lines.append(f"<pre>{_e(short_detail)}</pre>")
    lines.append("Try again or check settings/logs.")
    return _join(lines)


def format_redemption_history(stats: dict, recent: list[dict]) -> str:
    lines = [
        "📜 <b>REDEMPTION HISTORY</b>",
        f"💵 Total records: {stats['total']}",
        f"✅ Success: {stats['success']} • ❌ Failed: {stats['failed']}",
        f"📦 Total size redeemed: {stats['total_size']:.4f} shares",
    ]
    if not recent:
        lines.append("No redemptions recorded yet.")
        return _join(lines)

    lines.append("")
    lines.append("Recent")
    for r in recent:
        ts = r.get("created_at", "")[:16]
        title = _e((r.get("title") or r.get("condition_id", "Unknown"))[:45])
        size = r.get("size", 0)
        status = r.get("status", "?")
        icon = "✅" if status == "success" else "❌"
        tx = r.get("tx_hash") or ""
        short_tx = tx[:8] + "..." if tx else "N/A"
        lines.append(f"{icon} {ts} • {title}")
        lines.append(f"   {size:.4f} sh • <code>{_e(short_tx)}</code>")
    return _join(lines)


# ---------------------------------------------------------------------------
# Dashboards
# ---------------------------------------------------------------------------

def format_signal_stats(stats: dict[str, Any], label: str = "All Time") -> str:
    streak_str = "0"
    if stats.get("current_streak") and stats.get("current_streak_type"):
        streak_str = f"{stats['current_streak']}{stats['current_streak_type']}"

    return _join([
        f"🎯 <b>SIGNALS</b> • {label.upper()}",
        f"⚡ Total: {stats['total_signals']}",
        f"✅ Wins: {stats['wins']} • ❌ Losses: {stats['losses']}",
        f"📈 Win rate: {stats['win_pct']}%",
        f"🔥 Current streak: {streak_str}",
        f"🏆 Best win streak: {stats['best_win_streak']}",
        f"🧊 Worst loss streak: {stats['worst_loss_streak']}",
        f"⏭️ Skipped: {stats['skip_count']}",
    ])


def format_trade_stats(stats: dict[str, Any], label: str = "All Time") -> str:
    streak_str = "0"
    if stats.get("current_streak") and stats.get("current_streak_type"):
        streak_str = f"{stats['current_streak']}{stats['current_streak_type']}"

    sign = "+" if stats["net_pnl"] >= 0 else ""
    roi_sign = "+" if stats["roi_pct"] >= 0 else ""
    return _join([
        f"💹 <b>TRADES</b> • {label.upper()}",
        f"📊 Total trades: {stats['total_trades']}",
        f"✅ Wins: {stats['wins']} • ❌ Losses: {stats['losses']}",
        f"📈 Win rate: {stats['win_pct']}%",
        f"💵 Deployed: ${stats['total_deployed']:.2f}",
        f"💵 Returned: ${stats['total_returned']:.2f}",
        f"💰 Net P&L: {sign}${stats['net_pnl']:.2f}",
        f"📉 ROI: {roi_sign}{stats['roi_pct']}%",
        f"🔥 Current streak: {streak_str}",
        f"🏆 Best win streak: {stats['best_win_streak']}",
    ])


def format_status(
    connected: bool,
    balance: float | None,
    autotrade: bool,
    trade_amount: float,
    open_positions: int,
    uptime_str: str,
    last_signal: str | None,
    auto_redeem: bool = False,
    demo_trade_enabled: bool = False,
    demo_bankroll: float | None = None,
    trade_mode: str = "fixed",
    trade_pct: float = 5.0,
) -> str:
    conn_icon = "✅" if connected else "❌"
    conn_text = "Connected" if connected else "Disconnected"
    bal_text = f"${balance:.2f}" if balance is not None else "N/A"
    mode_text = f"PCT {trade_pct:.1f}%" if trade_mode == "pct" else f"FIXED ${trade_amount:.2f}"
    sig_text = last_signal or "None"

    lines = [
        f"📊 <b>OVERVIEW</b> • {'DEMO' if demo_trade_enabled else 'LIVE'}",
        f"{conn_icon} Polymarket/API: {conn_text}",
        f"🏦 Balance: {bal_text}",
        f"📦 Open positions: {open_positions}",
        "",
        "⚙️ Runtime",
        f"• AutoTrade: {'ON' if autotrade else 'OFF'}",
        f"• Auto-Redeem: {'ON' if auto_redeem else 'OFF'}",
        f"• Trade mode: {mode_text}",
        f"• Uptime: {uptime_str}",
        f"• Last signal: {sig_text}",
    ]
    if demo_bankroll is not None:
        lines.append(f"• Demo bankroll: ${demo_bankroll:.2f}")
    return _join(lines)


def format_recent_signals(signals: list[dict[str, Any]]) -> str:
    if not signals:
        return "\n\nRecent\n• No signals recorded yet."
    lines = ["", "Recent"]
    for s in signals:
        ss = s["slot_start"].split(" ")[-1] if " " in s["slot_start"] else s["slot_start"]
        se = s["slot_end"].split(" ")[-1] if " " in s["slot_end"] else s["slot_end"]
        if s["skipped"]:
            lines.append(f"• {ss}-{se} UTC  ⏭️ skipped")
        else:
            icon = "✅" if s.get("is_win") == 1 else ("❌" if s.get("is_win") == 0 else "⏳")
            side_icon = _side_emoji(s["side"])
            lines.append(f"• {ss}-{se} UTC  {side_icon} {s['side']}  ${s.get('entry_price', 0):.2f}  {icon}")
    return _join(lines)


def format_recent_trades(trades: list[dict[str, Any]]) -> str:
    if not trades:
        return "\n\nRecent\n• No trades recorded yet."
    lines = ["", "Recent"]
    for t in trades:
        ss = t["slot_start"].split(" ")[-1] if " " in t["slot_start"] else t["slot_start"]
        se = t["slot_end"].split(" ")[-1] if " " in t["slot_end"] else t["slot_end"]
        icon = "✅" if t.get("is_win") == 1 else ("❌" if t.get("is_win") == 0 else "⏳")
        pnl_str = ""
        if t.get("pnl") is not None:
            sign = "+" if t["pnl"] >= 0 else ""
            pnl_str = f"  {sign}${t['pnl']:.2f}"
        lines.append(f"• {ss}-{se} UTC  {_side_emoji(t['side'])} {t['side']}  ${t['amount_usdc']:.2f}{pnl_str} {icon}")
    return _join(lines)


def format_help() -> str:
    return _join([
        "❓ <b>HELP</b>",
        "Quick actions",
        "• /status — account + bot health",
        "• /signals — signal analytics",
        "• /trades — trade analytics",
        "• /patterns — pattern performance",
        "• /redeem — manual redeem flow",
        "• /redemptions — redemption history",
        "• /settings — execution/risk/demo controls",
        "• /demo — demo performance",
        "• /model_status /model_compare /retrain /promote_model",
        "",
        "How it works",
        "• Evaluates BTC 5-minute slots and sends UP/DOWN signal or skip.",
        "• Executes configured trade mode and resolves outcomes automatically.",
        "• Auto-redeem can collect settled positions on Polygon.",
    ])


# ---------------------------------------------------------------------------
# Demo / pattern formatters
# ---------------------------------------------------------------------------

def format_demo_stats(stats: dict, bankroll: float, label: str = "All Time") -> str:
    sign = "+" if stats["net_pnl"] >= 0 else ""
    roi_sign = "+" if stats["roi_pct"] >= 0 else ""
    return _join([
        f"🧪 <b>DEMO DASHBOARD</b> • {label.upper()}",
        f"📊 Total trades: {stats['total_trades']}",
        f"✅ Wins: {stats['wins']} • ❌ Losses: {stats['losses']}",
        f"📈 Win rate: {stats['win_pct']}%",
        f"💵 Deployed: ${stats['total_deployed']:.2f}",
        f"💵 Returned: ${stats['total_returned']:.2f}",
        f"💰 Net P&L: {sign}${stats['net_pnl']:.2f}",
        f"📉 ROI: {roi_sign}{stats['roi_pct']}%",
        f"🏦 Bankroll: ${bankroll:.2f}",
    ])


def format_demo_recent_trades(trades: list) -> str:
    if not trades:
        return "\n\nRecent demo trades\n• None yet."
    lines = ["", "Recent demo trades"]
    for t in trades:
        ss = t["slot_start"].split(" ")[-1] if " " in t["slot_start"] else t["slot_start"]
        se = t["slot_end"].split(" ")[-1] if " " in t["slot_end"] else t["slot_end"]
        icon = "✅" if t.get("is_win") == 1 else ("❌" if t.get("is_win") == 0 else "⏳")
        pnl_str = ""
        if t.get("pnl") is not None:
            s = "+" if t["pnl"] >= 0 else ""
            pnl_str = f" {s}${t['pnl']:.2f}"
        lines.append(f"• {ss}-{se} UTC  {_side_emoji(t['side'])} {t['side']}  ${t['amount_usdc']:.2f}{pnl_str} {icon}")
    return _join(lines)


def format_pattern_stats(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return _join([
            "🧩 <b>PATTERN PERFORMANCE</b>",
            "No resolved real trades yet.",
        ])

    lines = ["🧩 <b>PATTERN PERFORMANCE</b>"]
    for r in rows:
        wl = f"{r['wl_ratio']}" if r["wl_ratio"] != float("inf") else "∞"
        roi_sign = "+" if r["roi_pct"] >= 0 else ""
        pnl_sign = "+" if r["net_pnl"] >= 0 else ""
        lines += [
            "",
            f"• <b>{r['pattern']}</b> ({r['total_trades']} trades • last {str(r['last_seen'])[:16]})",
            f"  ✅ {r['wins']}W  ❌ {r['losses']}L  📈 {r['win_pct']}%  W/L {wl}",
            f"  💵 ${r['total_deployed']:.2f} deployed • 💰 {pnl_sign}${r['net_pnl']:.2f} • ROI {roi_sign}{r['roi_pct']}%",
        ]
    return _join(lines)


# ---------------------------------------------------------------------------
# ML model formatters
# ---------------------------------------------------------------------------

def format_model_status(slot: str, meta: dict, threshold: float) -> str:
    down_enabled = meta.get("down_enabled", False)
    down_thr = meta.get("down_threshold", round(1.0 - threshold, 4))
    down_val_wr = meta.get("down_val_wr")
    down_test_wr = meta.get("down_test_wr")
    down_tpd = meta.get("down_test_tpd", meta.get("down_val_tpd", 0))

    up_test = meta.get("test_wr", 0) * 100
    up_gate = "✅ PASS" if up_test >= 59.0 else "❌ FAIL"

    lines = [
        f"🤖 <b>MODEL STATUS</b> • {slot.upper()}",
        f"📅 Trained: {str(meta.get('train_date', 'N/A'))[:16]} UTC",
        f"📊 Samples: {meta.get('sample_count', 0):,}",
        "",
        f"↑ UP side: {up_gate}",
        f"• Val/Test WR: {meta.get('val_wr', 0)*100:.1f}% / {meta.get('test_wr', 0)*100:.1f}%",
        f"• Threshold: ≥ {threshold*100:.1f}%",
        f"• Trades/day: {meta.get('test_trades_per_day', 0):.1f}",
    ]

    if down_val_wr is not None and down_test_wr is not None:
        lines += [
            "",
            f"↓ DOWN side: {'✅ ENABLED' if down_enabled else '⛔ DISABLED'}",
            f"• Val/Test WR: {down_val_wr*100:.1f}% / {down_test_wr*100:.1f}%",
            f"• Threshold: ≥ {down_thr*100:.1f}%",
            f"• Trades/day: {down_tpd:.1f}",
        ]
    else:
        lines += ["", "↓ DOWN side: ⛔ not validated"]

    return _join(lines)


def format_model_compare(current_meta: dict, candidate_meta: dict) -> str:
    def _fmt(m: dict, label: str) -> list[str]:
        down_enabled = m.get("down_enabled", False)
        down_icon = "✅" if down_enabled else "⛔"
        down_thr = m.get("down_threshold", round(1.0 - m.get("threshold", 0.535), 4))
        down_val_wr = m.get("down_val_wr")
        down_test_wr = m.get("down_test_wr")
        down_tpd = m.get("down_test_tpd", m.get("down_val_tpd", 0))

        rows = [
            f"<b>{label}</b>",
            f"• Trained: {str(m.get('train_date', 'N/A'))[:19]}",
            f"• Samples: {m.get('sample_count', 0):,}",
            f"• UP thr {m.get('threshold', 0):.3f} | val {m.get('val_wr', 0)*100:.2f}% | test {m.get('test_wr', 0)*100:.2f}% | tpd {m.get('test_trades_per_day', 0):.1f}",
        ]
        if down_val_wr is not None and down_test_wr is not None:
            rows.append(
                f"• DOWN {down_icon} thr {down_thr:.3f} | val {down_val_wr*100:.2f}% | test {down_test_wr*100:.2f}% | tpd {down_tpd:.1f}"
            )
        else:
            rows.append(f"• DOWN {down_icon} not validated | thr {down_thr:.3f}")
        return rows

    lines = ["📊 <b>MODEL COMPARE</b>"]
    lines.extend(_fmt(current_meta, "CURRENT"))
    lines.append("")
    lines.extend(_fmt(candidate_meta, "CANDIDATE"))
    lines.append("")
    lines.append("Use /promote_model to deploy candidate.")
    return _join(lines)


def format_retrain_started() -> str:
    return _join([
        "🔁 <b>RETRAIN QUEUED</b>",
        "Fetching data and training LightGBM.",
        "This can take ~5–10 minutes.",
    ])


def format_retrain_blocked(meta: dict, threshold: float) -> str:
    gate = 0.59
    up_test = meta.get("test_wr", 0)
    shortfall = (up_test - gate) * 100

    down_enabled = meta.get("down_enabled", False)
    down_thr = meta.get("down_threshold", round(1.0 - threshold, 4))
    down_val_wr = meta.get("down_val_wr")
    down_test_wr = meta.get("down_test_wr")

    lines = [
        "⚠️ <b>RETRAIN COMPLETE — GATE NOT PASSED</b>",
        f"📅 Trained: {str(meta.get('train_date', 'N/A'))[:16]} UTC",
        f"📊 Samples: {meta.get('sample_count', 0):,}",
        f"↑ UP gate: FAIL ({shortfall:+.1f}%)",
        f"• Val/Test WR: {meta.get('val_wr', 0)*100:.1f}% / {up_test*100:.1f}% (min {gate*100:.1f}%)",
        f"• Threshold: ≥ {threshold*100:.1f}%",
    ]
    if down_val_wr is not None and down_test_wr is not None:
        lines += [
            f"↓ DOWN: {'ENABLED' if down_enabled else 'DISABLED'}",
            f"• Val/Test WR: {down_val_wr*100:.1f}% / {down_test_wr*100:.1f}%",
            f"• Threshold: ≥ {down_thr*100:.1f}%",
        ]
    else:
        lines.append("↓ DOWN: not validated")
    lines.append("Candidate saved; choose Promote Anyway or Discard.")
    return _join(lines)


def format_retrain_complete(meta: dict, threshold: float) -> str:
    gate = 0.59
    up_test = meta.get("test_wr", 0)
    up_margin = (up_test - gate) * 100

    down_enabled = meta.get("down_enabled", False)
    down_thr = meta.get("down_threshold", round(1.0 - threshold, 4))
    down_val_wr = meta.get("down_val_wr")
    down_test_wr = meta.get("down_test_wr")

    lines = [
        "✅ <b>RETRAIN COMPLETE</b>",
        f"📅 Trained: {str(meta.get('train_date', 'N/A'))[:16]} UTC",
        f"📊 Samples: {meta.get('sample_count', 0):,}",
        f"↑ UP gate: PASS ({up_margin:+.1f}%)",
        f"• Val/Test WR: {meta.get('val_wr', 0)*100:.1f}% / {up_test*100:.1f}%",
        f"• Threshold: ≥ {threshold*100:.1f}%",
    ]
    if down_val_wr is not None and down_test_wr is not None:
        lines += [
            f"↓ DOWN: {'ENABLED' if down_enabled else 'DISABLED'}",
            f"• Val/Test WR: {down_val_wr*100:.1f}% / {down_test_wr*100:.1f}%",
            f"• Threshold: ≥ {down_thr*100:.1f}%",
        ]
    else:
        lines.append("↓ DOWN: not validated")
    return _join(lines)


def format_set_threshold(threshold: float) -> str:
    return _join([
        f"✅ <b>UP threshold set to {threshold:.3f}</b>",
        "Active on next signal check.",
        f"Signals LONG only when p_up ≥ <b>{threshold:.3f}</b>.",
    ])


def format_set_down_threshold(threshold: float) -> str:
    return _join([
        f"✅ <b>DOWN threshold set to {threshold:.3f}</b>",
        "Active on next signal check.",
        f"Signals SHORT only when p_down ≥ <b>{threshold:.3f}</b>.",
    ])
