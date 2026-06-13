# AI Escrow on GenLayer

A decentralized AI-powered escrow platform built with GenLayer Intelligent Contracts and a modern React frontend (inspired by Lovable.dev genaiescrow.lovable.app).

## Features
- Create AI-verified jobs/escrow
- Freelancer acceptance & submission
- LLM-powered verification using GenLayer primitives
- Dispute resolution via "Internet Court"
- Wallet integration (GenLayer Studio / EVM compatible)

## Quick Start

```bash
# Frontend
cd frontend
npm install
npm run dev

# Contract (GenLayer Studio)
genlayer deploy contracts/aiescrow.py
```

Live Demo: https://genaiescrow.lovable.app/
Contract: 0x6d63c8eD36cca2e2E692E36e805BBbF9a4e4D7aa

## Structure
- `contracts/` - GenLayer Python Intelligent Contract
- `frontend/` - Next.js / React app
- `tests/` - Unit tests
- `deploy/` - Deployment scripts

## Tech Stack
- **Backend**: GenLayer (Python + LLM + web_fetch)
- **Frontend**: React, Tailwind, Wallet Connect
- **Storage**: Supabase / IPFS for submissions
