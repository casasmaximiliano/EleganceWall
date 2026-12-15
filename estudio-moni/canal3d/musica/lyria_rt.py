"""Música con Lyria RealTime (experimental). Uso: python3 lyria_rt.py salida.wav segundos "prompt" [bpm]"""
import asyncio, sys, os, wave
from google import genai
from google.genai import types
out, seg, prompt = sys.argv[1], float(sys.argv[2]), sys.argv[3]; bpm = int(sys.argv[4]) if len(sys.argv) > 4 else 92
async def main():
    c = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "x"), http_options={"api_version": "v1alpha"})
    buf = bytearray(); need = int(seg * 48000 * 2 * 2)
    async with c.aio.live.music.connect(model="models/lyria-realtime-exp") as s:
        await s.set_weighted_prompts(prompts=[types.WeightedPrompt(text=prompt, weight=1.0)])
        await s.set_music_generation_config(config=types.LiveMusicGenerationConfig(bpm=bpm, temperature=1.0))
        await s.play()
        async for msg in s.receive():
            if msg.server_content and msg.server_content.audio_chunks:
                for ch in msg.server_content.audio_chunks: buf.extend(ch.data)
            if len(buf) >= need: break
    with wave.open(out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(bytes(buf[:need]))
    print("ok", out, len(buf))
asyncio.run(main())
