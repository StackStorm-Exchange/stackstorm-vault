from read_field import VaultReadFieldAction
from tests.vault_action_tests_base import VaultActionTestCase


class ReadFieldActionTestCase(VaultActionTestCase):
    action_cls = VaultReadFieldAction

    secret_v2 = True

    def test_read_Field(self):
        # setup
        self.client.write("secret/stanley", cert="public", key="private")

        # test
        action = self.get_action_instance(config=self.dummy_pack_config)
        ok, result = action.run(path="secret/stanley", field="cert")
        self.assertTrue(ok)
        self.assertEqual(result, "public")

        # cleanup
        self.client.delete("secret/stanley")

    def test_read_field_kv2(self):
        # setup
        self.client.kv.v2.create_or_update_secret(
            path="stanley",
            secret={"cert": "public", "key": "private"},
            mount_point="kvv2",
        )

        # test
        action = self.get_action_instance(config=self.dummy_pack_config)
        ok, result = action.run(path="kvv2/data/stanley", field="cert")
        self.assertTrue(ok)
        self.assertEqual(result, "public")

        # cleanup
        self.client.kv.v2.delete_metadata_and_all_versions(
            path="stanley",
            mount_point="kvv2",
        )

    def test_read_field_missing_field(self):
        # setup
        self.client.write("secret/stanley", cert="public", key="private")

        # test
        action = self.get_action_instance(config=self.dummy_pack_config)
        ok, result = action.run(path="secret/stanley", field="chain")
        self.assertFalse(ok)
        self.assertNotIn("private", result)

        # cleanup
        self.client.delete("secret/stanley")

    def test_read_field_missing_path(self):
        action = self.get_action_instance(config=self.dummy_pack_config)
        ok, _ = action.run(path="secret/does-not-exist", field="cert")
        self.assertFalse(ok)
