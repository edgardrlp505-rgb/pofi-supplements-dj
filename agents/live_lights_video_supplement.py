"""POFI Live Lights Video Supplement - compact Agentverse Hosted. HALF PRICE 3 credits. No API keys. English only.
Test: goal=DMX lights and Resolume visuals synced to drop, genre=dubstep, bpm=140, level=producer, platform=DMX + Resolume + OBS
By Cyclone / DJ LOPZY. Presets/steps only, no binary plugins, no real-time control."""
import json,re
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec
class SupplementRequest(Model):
    goal: str = Field(default="build the show faster")
    genre: str = Field(default="dubstep")
    bpm: int = Field(default=140, ge=60, le=220)
    level: str = Field(default="producer")
    platform: str = Field(default="")
class SupplementResponse(Model):
    summary: str
    presets: list[str]
    workflow: list[str]
    automation: list[str]
    checklist: list[str]
    note: str
NAME='POFI Live Lights Video Supplement'
PRESETS=['DMX map: Universe 1 movers, 2 wash/strobes, 3 LED bars; address plan no overlap', 'Resolume: 3 layers logo/visuals/FX, BPM sync tap, FFT audio input, slice LED wall', 'OBS: scenes Host / Booth / Crowd / Logo, NDI or capture, audio delay matched to video']
WORKFLOW=['Show cues: intro cyan slow, build magenta chase, drop white hit + lasers, break ultraviolet wash', 'Timecode/Ableton Link/MIDI clock from DJ software, grandMA/Chamsys/QLC+ cue list', 'Safety: haze level, laser zones above heads, strobe warning, emergency blackout button']
AUTOMATION=['OSC/MIDI mapping: energy fader, scene triggers 1-8, blackout always mapped', 'Record multicam ISO + program, backup visuals local SSD, UPS for control laptop', 'Rehearse cue sheet with DJ markers, never reveal surprise track in visuals/text']
CHECKLIST=['Test DMX termination and cable runs', 'Check flicker on camera shutter', 'Backup show file and spare cables']
def handler(req):
    beat=round(60000/max(req.bpm,1))
    return SupplementResponse(summary=f"{NAME} — half price, 3 credits. Goal: {req.goal}. Genre {req.genre} at {req.bpm} BPM (one beat = {beat} ms), level {req.level}" + (f", platform {req.platform}." if req.platform else "."),
        presets=PRESETS, workflow=WORKFLOW, automation=AUTOMATION, checklist=CHECKLIST,
        note="Half-price supplement: presets, workflow and automation plan for Live Lights Video only. It does not install binary plugins, control software/devices in real time, or replace licensed tools; apply the values in your own licensed setup.")
def desde_texto(texto):
    if texto.strip().startswith("{"):
        req=SupplementRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=SupplementRequest(goal=kv.get("goal","build the show faster"),genre=kv.get("genre","dubstep"),bpm=int(float(kv.get("bpm",140))),level=kv.get("level","producer"),platform=kv.get("platform",""))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🧩 {NAME} — 3 credits (half price)\n"+r.summary+sec("Presets",r.presets)+sec("Workflow",r.workflow)+sec("Automation",r.automation)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='goal=DMX lights and Resolume visuals synced to drop, genre=dubstep, bpm=140, level=producer, platform=DMX + Resolume + OBS'
agent=Agent(name="pofi-live-lights-video-supplement",description="Half price POFI Live Lights Video Supplement for Live Lights Video: presets, workflow, automation and checklist. Plan/presets/steps only, no binary plugins, no real-time control. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['live lights video',"supplement","presets","automation","half price","pofi"]})
chat=Protocol(spec=chat_protocol_spec)
@chat.on_message(ChatMessage)
async def on_chat(ctx:Context,sender:str,msg:ChatMessage):
    await ctx.send(sender,ChatAcknowledgement(timestamp=datetime.now(timezone.utc),acknowledged_msg_id=msg.msg_id))
    try: respuesta=desde_texto(msg.text() or "")
    except Exception as e: respuesta=f"I could not process that ({e}). Try: {EXAMPLE}"
    await ctx.send(sender,ChatMessage(timestamp=datetime.now(timezone.utc),msg_id=uuid4(),content=[TextContent(type="text",text=respuesta)]))
@chat.on_message(ChatAcknowledgement)
async def on_ack(ctx:Context,sender:str,msg:ChatAcknowledgement): pass
agent.include(chat,publish_manifest=True)
structured=Protocol(name="pofi-live-lights-video-supplement-structured",version="1.0.0")
@structured.on_message(SupplementRequest,replies={SupplementResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
