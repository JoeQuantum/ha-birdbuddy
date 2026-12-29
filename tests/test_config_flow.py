"""Test the Bird Buddy config flow."""

from unittest.mock import PropertyMock, patch

from birdbuddy.exceptions import AuthenticationFailedError, NoResponseError
from birdbuddy.user import BirdBuddyUser
from homeassistant import config_entries
from homeassistant.helpers.selector import TextSelector, TextSelectorType
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType

from custom_components.birdbuddy.const import DOMAIN


async def test_form(hass: HomeAssistant) -> None:
    """Test we get the form."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result.get("type") == FlowResultType.FORM
    assert result.get("errors") is None
    schema = result.get("data_schema")
    assert schema is not None
    password = schema.schema["password"]
    assert isinstance(password, TextSelector)
    assert password.config["type"] == TextSelectorType.PASSWORD
    assert "old-password" not in str(password.serialize())

    with (
        patch(
            "birdbuddy.client.BirdBuddy.refresh",
            return_value=True,
        ),
        patch(
            "birdbuddy.client.BirdBuddy.user",
            new_callable=PropertyMock,
            return_value=BirdBuddyUser(
                {
                    "id": "account-test-id",
                    "name": "Test User",
                    "email": "test@email.com",
                }
            ),
        ),
        patch(
            "custom_components.birdbuddy.async_setup_entry",
            return_value=True,
        ) as mock_setup_entry,
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                "email": "test@email.com",
                "password": "test-password",
            },
        )
        await hass.async_block_till_done()

    assert result2.get("type") == FlowResultType.CREATE_ENTRY
    assert result2.get("title") == "Test User"
    assert result2.get("data") == {
        "email": "test@email.com",
        "password": "test-password",
        "account_id": "account-test-id",
    }
    assert len(mock_setup_entry.mock_calls) == 1


async def test_form_invalid_auth(hass: HomeAssistant, caplog) -> None:
    """Test we handle invalid auth."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )

    with patch(
        "birdbuddy.client.BirdBuddy.refresh",
        side_effect=AuthenticationFailedError("test-password"),
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                "email": "test@email.com",
                "password": "test-password",
            },
        )

    assert result2.get("type") == FlowResultType.FORM
    assert result2.get("errors") == {"base": "invalid_auth"}
    assert "test-password" not in str(result2) + caplog.text


async def test_form_cannot_connect(hass: HomeAssistant) -> None:
    """Test we handle cannot connect error."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )

    with patch(
        "birdbuddy.client.BirdBuddy.refresh",
        side_effect=NoResponseError,
    ):
        result2 = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                "email": "test@email.com",
                "password": "test-password",
            },
        )

    assert result2.get("type") == FlowResultType.FORM
    assert result2.get("errors") == {"base": "cannot_connect"}
