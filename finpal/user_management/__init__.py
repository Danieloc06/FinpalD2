import hashlib

_USERS = {
    "u1": {"name": "Aoife Murphy", "email": "aoife@example.test", "age": 29, "savings_eur": 14200,
           "risk_tolerance": "low", "goal": "first home deposit"},
    "u2": {"name": "Conor Walsh", "email": "conor@example.test", "age": 41, "savings_eur": 52000,
           "risk_tolerance": "medium", "goal": "children's education"},
    "u3": {"name": "Niamh Byrne", "email": "niamh@example.test", "age": 55, "savings_eur": 98000,
           "risk_tolerance": "low", "goal": "retirement"},
    "u4": {"name": "Seán Doyle", "email": "sean@example.test", "age": 23, "savings_eur": 3100,
           "risk_tolerance": "high", "goal": "learn about investing"},
}
_SALT = "finpal-demo-salt"

def _band(n, step):
    lo = (n // step) * step
    return f"{lo}-{lo + step - 1}"

class UserManagement:
    def exists(self, user_id):
        return user_id in _USERS

    def list_public(self):
        return [{"user_id": u, "name": d["name"]} for u, d in _USERS.items()]

    def profile_view(self, user_id): # Client-facing profile (stable interface): everything except contact details.
        d = _USERS.get(user_id)
        if d is None:
            return None
        return {"user_id": user_id, "name": d["name"], "goal": d["goal"], "risk_tolerance": d["risk_tolerance"]}

    def pseudonymise(self, user_id): # Minimised context for the LLM: no name, email, exact age or exact savings.
        d = _USERS.get(user_id)
        if d is None:
            return {}
        ref = hashlib.sha256((_SALT + user_id).encode()).hexdigest()[:10]
        return {"user_ref": ref, "age_band": _band(d["age"], 10), "savings_band_eur": _band(d["savings_eur"], 25000),
                "risk_tolerance": d["risk_tolerance"], "goal": d["goal"]} # these details won't be used as there's no guidance functionality in the app
    # the details are examples of how they may look