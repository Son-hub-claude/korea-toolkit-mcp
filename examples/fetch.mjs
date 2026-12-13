// Pay-per-call HTTP example: one GET, payment handled automatically on 402.
// npm i @x402/fetch @x402/evm viem   ·   PRIVATE_KEY=0x... node fetch.mjs
// The wallet needs a little USDC on Base (each call costs $0.001–$0.02).
import { wrapFetchWithPaymentFromConfig, decodePaymentResponseHeader } from '@x402/fetch';
import { ExactEvmScheme } from '@x402/evm';
import { privateKeyToAccount } from 'viem/accounts';

const BASE = process.env.API_BASE || 'https://api.koreaapi.dev';
const NETWORK = process.env.NETWORK || 'eip155:8453'; // Base mainnet
const account = privateKeyToAccount(process.env.PRIVATE_KEY);
const pay = wrapFetchWithPaymentFromConfig(fetch, { schemes: [{ network: NETWORK, client: new ExactEvmScheme(account) }] });

const url = `${BASE}/v1/romanize?type=address&text=${encodeURIComponent('서울특별시 강남구 테헤란로 152')}`;
const res = await pay(url);
console.log(res.status, await res.json());
const receipt = res.headers.get('payment-response') || res.headers.get('x-payment-response');
if (receipt) console.log('paid:', decodePaymentResponseHeader(receipt));
