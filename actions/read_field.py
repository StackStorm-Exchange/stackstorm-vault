from lib import action


def _secret_fields(value):
    """
    Return the secret's fields from a raw read response.

    KV v2 paths (<mount>/data/<path>) nest the fields one level deeper,
    next to the version metadata.
    """
    data = value.get("data")
    if (
        isinstance(data, dict)
        and isinstance(data.get("data"), dict)
        and isinstance(data.get("metadata"), dict)
        and "created_time" in data["metadata"]
    ):
        return data["data"]
    return data


class VaultReadFieldAction(action.VaultBaseAction):
    """
    Return a single field of a secret. The other fields (e.g. a private key
    stored next to its certificate) never leave the action, so they are not
    stored in the execution result nor shown in the API/UI.
    """

    def run(self, path, field, profile_name=None):
        super().run(profile_name=profile_name)
        value = self.vault.read(path)
        if not value:
            return (False, f"Key was not found in path {path}")

        data = _secret_fields(value)
        if not isinstance(data, dict) or field not in data:
            return (False, f"Field '{field}' not found in path {path}")

        return (True, data[field])
