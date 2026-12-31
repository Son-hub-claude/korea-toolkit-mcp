# packages: authlib requests
# task: OAuth2 and JWT/JOSE operations
import time

from authlib.integrations.requests_client import OAuth2Session
from authlib.jose import JsonWebKey, jwt
from authlib.common.security import generate_token

client = OAuth2Session("client-id", "client-secret", scope="openid profile",
                       redirect_uri="http://localhost/callback", code_challenge_method="S256")
verifier = generate_token(48)
url, state = client.create_authorization_url("https://auth.example.com/authorize",
                                             code_verifier=verifier)
print(url)
print("state:", state)

key = JsonWebKey.generate_key("RSA", 2048, is_private=True)
header = {"alg": "RS256", "kid": "k1"}
claims = {"iss": "https://auth.example.com", "sub": "123", "aud": "client-id",
          "exp": int(time.time()) + 600, "iat": int(time.time())}
token = jwt.encode(header, claims, key)
print(token[:60], "...")

public = key.as_dict(is_private=False)
decoded = jwt.decode(token, JsonWebKey.import_key(public), claims_options={
    "iss": {"essential": True, "value": "https://auth.example.com"},
    "aud": {"essential": True, "value": "client-id"},
})
decoded.validate()
print(dict(decoded))
print(public["kty"], public["e"])
