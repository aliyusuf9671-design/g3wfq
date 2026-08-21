import os
import tempfile


with tempfile.TemporaryDirectory() as directory:
    os.environ["CONFIG_DIRECTORY"] = directory
    from config import load_config

    guild_id = "123456789"
    verification = load_config(guild_id)["verification"]
    assert "verification_url" not in verification
    assert verification["button_text"] == "Verify"
    assert verification["button_emoji"] == "✅"
    print("ComVerify URL-free verification configuration OK")
