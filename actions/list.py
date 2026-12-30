from lib import action


class VaultListAction(action.VaultBaseAction):
    def run(self, path, profile_name=None):
        super().run(profile_name=profile_name)
        value = self.vault.list(path)
        if value:
            return (True, value)

        return (False, f"Nothing found in path {path}")
