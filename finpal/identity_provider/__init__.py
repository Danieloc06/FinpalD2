import hmac

_DEMO_PASSWORD = "finpal-demo"  # demo only; real credentials/IdP in target

class MockIdentityProvider:
    def authenticate(self, user_id, password):
        return user_id if hmac.compare_digest(password or "", _DEMO_PASSWORD) else None