C:/Python312/python.exe -m streamlit run app.pyimport streamlit as st

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="Transaction Decoder", layout="wide")

st.title("Transaction Decoder: From Hex to Human")
st.caption("Translate raw Ethereum transactions into a human-readable explanation.")

# ----------------------------
# Input
# ----------------------------
tx_hash = st.text_input(
    "Transaction hash",
    placeholder="0x… (paste an Ethereum transaction hash)",
)

col1, col2 = st.columns([1, 3])
with col1:
    decode_clicked = st.button("Decode", type="primary")

# ----------------------------
# Helpers (mock logic for now)
# ----------------------------
def risk_badge(risk_level: str) -> None:
    """Display a simple risk badge."""
    if risk_level == "high":
        st.error("🔴 High Risk")
    elif risk_level == "medium":
        st.warning("🟡 Medium Risk")
    else:
        st.success("🟢 Low Risk")

def mock_decode(_tx_hash: str) -> dict:
    """
    Mock decoded output (placeholder).
    Later your teammates will replace this with real backend decoding.
    """
    return {
        "status": "success",
        "from": "0xA1b2…c3D4",
        "to": "0xDeF0…1234",
        "value_eth": 0.0,
        "function_name": "approve(address,uint256)",
        "function_params": {
            "spender": "0xUniswapRouter…",
            "amount": "UNLIMITED",
        },
        "events": [
            {"type": "approval", "token": "USDT", "owner": "0xA1b2…c3D4", "spender": "0xUniswapRouter…", "amount": "UNLIMITED"},
        ],
        "risk_flags": ["unlimited_approval", "contract_interaction"],
        "risk_level": "high",
        "expected": "You expected to allow a dApp to spend tokens for one action.",
        "actual": "You granted a persistent (unlimited) spending permission until revoked.",
        "plain_english": "You approved UNLIMITED USDT spending to 0xUniswapRouter…. This permission remains active until you revoke it.",
    }

# ----------------------------
# Output (show sections)
# ----------------------------
st.divider()

# If user didn't click decode yet, still show empty sections (so the slide matches your plan)
if not decode_clicked:
    st.subheader("Transaction Overview")
    st.info("Waiting for input… paste a transaction hash and click **Decode**.")

    st.subheader("Decoded Action")
    st.write("—")

    st.subheader("Transfers & Approvals")
    st.write("—")

    st.subheader("Risk Flags")
    st.write("—")

    st.subheader("Expected vs Actual")
    st.write("—")

    st.subheader("Plain English Summary")
    st.write("—")

else:
    if not tx_hash or not tx_hash.startswith("0x") or len(tx_hash) < 10:
        st.warning("Please paste a valid transaction hash starting with 0x.")
        st.stop()

    with st.spinner("Decoding transaction (mock)…"):
        result = mock_decode(tx_hash)

    # 1) Transaction Overview
    st.subheader("Transaction Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Status", result.get("status", "unknown"))
    c2.metric("Value (ETH)", str(result.get("value_eth", "—")))
    c3.write(f"**From:** {result.get('from', '—')}")
    c4.write(f"**To:** {result.get('to', '—')}")

    # 2) Decoded Action
    st.subheader("Decoded Action")
    st.write(f"**Function:** `{result.get('function_name', '—')}`")
    params = result.get("function_params", {})
    if params:
        st.write("**Parameters:**")
        st.json(params)
    else:
        st.write("No parameters detected.")

    # 3) Transfers & Approvals
    st.subheader("Transfers & Approvals")
    events = result.get("events", [])
    if events:
        st.table(events)
    else:
        st.write("No transfers/approvals detected.")

    # 4) Risk Flags (badge)
    st.subheader("Risk Flags")
    risk_badge(result.get("risk_level", "low"))
    flags = result.get("risk_flags", [])
    if flags:
        st.write("Flags:", ", ".join([f"`{x}`" for x in flags]))
    else:
        st.write("No risk flags.")

    # 5) Expected vs Actual
    st.subheader("Expected vs Actual")
    colA, colB = st.columns(2)
    with colA:
        st.write("**Expected (user intent):**")
        st.write(result.get("expected", "—"))
    with colB:
        st.write("**Actual (on-chain effect):**")
        st.write(result.get("actual", "—"))

    # 6) Plain English Summary
    st.subheader("Plain English Summary")
    st.write(result.get("plain_english", "—"))