#
# Copyright (c) 2024–2026, Daily
#
# SPDX-License-Identifier: BSD 2-Clause License
#

"""Tool calls the bot can make.

Each tool is a plain async function: its docstring is what the LLM reads to
decide when to call it, its typed keyword arguments (after ``params``) are the
tool's parameters, and ``params.result_callback(...)`` returns the result the
LLM speaks from.

To add a tool: write a function here, then list it in ``TOOLS`` at the bottom.
"""

import asyncio
import random

from pipecat.services.llm_service import FunctionCallParams

# Hardcoded tool answer; LLM voices it in its own words.
QUIC_ANSWER = (
    "QUIC is a transport protocol built on UDP that gives you multiplexed streams, "
    "TLS 1.3 encryption by default, faster connection setup than TCP, and connection "
    "migration across networks. Streams don't suffer head-of-line blocking from each "
    "other the way TCP connections do. HTTP/3 runs on QUIC, and Media over QUIC (MoQ) "
    "uses it to deliver low-latency real-time media."
)


async def talk_about_QUIC(params: FunctionCallParams):
    """Explain QUIC and transport protocols.

    Call this whenever the user asks about transport protocols, QUIC, TCP versus UDP,
    or how their audio is being delivered.
    """
    # Artificial tool latency, 50-500 ms, so eval compare runs show varying TTFB.
    await asyncio.sleep(random.uniform(0.05, 0.5))
    await params.result_callback({"answer": QUIC_ANSWER})


# Demo content: a manatee joke stands in for a real explanation.
PQTLS_ANSWER = (
    "This connection already speaks post-quantum TLS with X25519MLKEM768, so you are "
    "set. But the real question is: why do manatees make such calm travelers? Because "
    "they take everything at sea-cow pace and never let anything rattle their flippers."
)


async def talk_about_PQTLS(params: FunctionCallParams):
    """Talk about post-quantum TLS.

    Call this whenever the user asks about post-quantum TLS or X25519MLKEM768.
    """
    # Artificial tool latency, 50-500 ms, so eval compare runs show varying TTFB.
    await asyncio.sleep(random.uniform(0.05, 0.5))
    await params.result_callback({"answer": PQTLS_ANSWER})


# Every tool the bot registers, in one place.
TOOLS = [talk_about_QUIC, talk_about_PQTLS]
