from contextlib import nullcontext
from importlib import import_module
from unittest.mock import MagicMock


def test_drone_sovereignty_page_renders_policy_title_and_sections():
    module = import_module("drone_sovereignty")
    st = MagicMock()
    st.tabs.return_value = [nullcontext() for _ in range(8)]
    st.columns.return_value = [MagicMock(), MagicMock(), MagicMock()]
    st.expander.return_value = nullcontext()

    module.render_drone_sovereignty_page(st)

    st.title.assert_called_once_with("🛩️ Drone Technology & Sovereignty of Pakistan")
    st.tabs.assert_called_once()
    assert st.tabs.call_args[0][0][0] == "National Overview"
    assert st.tabs.call_args[0][0][-1] == "Sources & Verification"
