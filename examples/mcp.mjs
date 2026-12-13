// MCP example: list tools for free, call one with automatic x402 payment.
// npm i @x402/mcp @x402/evm @modelcontextprotocol/sdk viem   ·   PRIVATE_KEY=0x... node mcp.mjs
import { createx402MCPClient } from '@x402/mcp';
import { ExactEvmScheme } from '@x402/evm/exact/client';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';
import { privateKeyToAccount } from 'viem/accounts';

const BASE = process.env.API_BASE || 'https://api.koreaapi.dev';
const NETWORK = process.env.NETWORK || 'eip155:8453';
const client = createx402MCPClient({
  name: 'korea-toolkit-example', version: '1.0.0',
  schemes: [{ network: NETWORK, client: new ExactEvmScheme(privateKeyToAccount(process.env.PRIVATE_KEY)) }],
  autoPayment: true,
  onPaymentRequested: async ({ paymentRequired }) => { console.log('paying', paymentRequired.accepts[0].amount, 'USDC base units'); return true; }
});
await client.connect(new StreamableHTTPClientTransport(new URL(`${BASE}/mcp`)));
const { tools } = await client.listTools();
console.log(tools.length, 'tools:', tools.map(t => t.name).join(', '));
const r = await client.callTool('korean_romanize_address_name', { text: '이민호', type: 'name' });
console.log(r.content?.[0]?.text);
await client.close();
