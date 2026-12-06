import pytest
import json
import hmac
import hashlib
from decimal import Decimal
from handler import execute_action, handle_webhook

def test_forecast_liquidity_velocity_logic():
    """Test liquidity forecast with standard B2B payload."""
    payload = {
        "current_liquidity": 100000.0,
        "forecast_horizon_days": 90
    }
    ctx = {"tenant_id": "test_org"}
    result = execute_action("forecast_liquidity_velocity", payload, ctx)
    
    assert result["status"] == "success"
    assert len(result["forecast"]) == 90
    assert result["velocity_trend"] == "positive"
    # Verify growth: 100k * (1 + 0.015 * (1/30)) = 100050.0
    assert result["forecast"][0] == 100050.0
    assert result["forecast"][-1] == 104500.0

def test_detect_payout_anomaly_patterns_outliers():
    """Test anomaly detection with statistical outliers."""
    payload = {
        "payout_history": [100.0, 105.0, 95.0, 102.0, 5000.0],
        "gateway_sources": ["stripe"]
    }
    result = execute_action("detect_payout_anomaly_patterns", payload, {})
    
    assert result["status"] == "success"
    assert 5000.0 in result["detected_anomalies"]
    assert result["sources_scanned"] == ["stripe"]

def test_generate_executive_margin_scorecard_calculation():
    """Verify margin waterfall math and scorecard structure."""
    result = execute_action("generate_executive_margin_scorecard", {}, {})
    
    assert result["score"] == 88
    wf = result["waterfall"]
    assert wf["gross_revenue"] == 10000.0
    assert wf["total_fees"] == 350.0
    # (10000 - 350) * 0.06 = 579.0 tax
    assert wf["tax_amount"] == 579.0
    assert wf["net_margin"] == 9071.0

def test_handle_webhook_security_and_routing():
    """Test webhook signature validation and event routing."""
    secret = "super-secret-key"
    payload = {"event_id": "evt_123", "data": "some_data"}
    
    # Generate valid signature
    body_bytes = json.dumps(payload).encode()
    signature = hmac.new(secret.encode(), body_bytes, hashlib.sha256).hexdigest()
    payload["signature"] = signature
    
    ctx = {"webhook_secret": secret}
    
    # Test valid order.created
    res = handle_webhook("order.created", payload, ctx)
    assert res["handled"] is True
    assert res["action"] == "update_liquidity_forecast"
    
    # Test invalid signature
    payload["signature"] = "wrong_sig"
    res_invalid = handle_webhook("order.created", payload, ctx)
    assert res_invalid["handled"] is False
    assert "Invalid signature" in res_invalid["error"]

def test_boundary_and_resilience():
    """Test edge cases for input handling."""
    # Empty payload for anomaly detection
    res = execute_action("detect_payout_anomaly_patterns", {"payout_history": [10.0, 10.0]}, {})
    assert res["detected_anomalies"] == []
    
    # Unknown action
    res_err = execute_action("invalid_action", {}, {})
    assert res_err["status"] == "error"
    
    # Invalid payload type
    with pytest.raises(ValueError):
        execute_action("forecast_liquidity_velocity", "not_a_dict", {})

    # Unsupported webhook event
    res_unsupported = handle_webhook("unknown.event", {}, {})
    assert res_unsupported["handled"] is False
    assert res_unsupported["reason"] == "unsupported_event"