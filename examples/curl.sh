#!/bin/sh
# Without payment you get HTTP 402 with the price, what the call returns, and a free sample link.
curl -s "https://api.koreaapi.dev/v1/romanize?type=address&text=%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C%20%EA%B0%95%EB%82%A8%EA%B5%AC%20%ED%85%8C%ED%97%A4%EB%9E%80%EB%A1%9C%20152"
echo
# Free (no payment): today's Korean public deadlines as JSON
curl -s https://koreaapi.dev/today.json
