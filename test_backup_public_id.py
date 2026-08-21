import asyncio

from api import ComVerifyAPI


class FakeAPI(ComVerifyAPI):
    def __init__(self):
        super().__init__("https://example.invalid")
        self.calls = []

    async def request(self, method, endpoint, data=None):
        self.calls.append((method, endpoint, data))
        if endpoint.startswith("/api/bot/backups?"):
            return 200, {"success": True, "backups": [{"id": "CVB-0123456789ABCDEF01234567", "status": "completed"}]}
        return 200, {"success": True, "backup_id": data["backup_id"], "snapshot": {"channels": [], "roles": []}}


async def main():
    api = FakeAPI()
    status, backups = await api.list_backups("project-key", "123456789")
    assert status == 200
    public_id = backups["backups"][0]["id"]
    assert public_id.startswith("CVB-") and len(public_id) == 28
    status, result = await api.fetch_backup("project-key", "123456789", public_id)
    assert status == 200 and result["backup_id"] == public_id
    assert api.calls[-1][2]["backup_id"] == public_id
    print("ComVerify public backup ID restore contract OK")


asyncio.run(main())
