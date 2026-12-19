"""POFI Rekordbox Supplement - compact Agentverse Hosted. HALF PRICE 3 credits. No API keys. English only.
Test: goal=prepare USB crates hot cues and grid, genre=dubstep, bpm=140, level=producer, platform=rekordbox 7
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
NAME='POFI Rekordbox Supplement'
PRESETS=['Grid: analyze dynamic for live recordings, normal for electronic; verify downbeat at drop', 'Hot cues: A intro, B build, C drop, D break, E outro; memory cues for mix points', 'Key: Camelot +1/-1 or relative major/minor, energy tag 1-10 in comments']
WORKFLOW=['Crates: Open / Peak / Close / Emergency, intelligent playlist BPM +-6 and key compatible', 'Export USB: FAT32/exFAT per player, Device Library Plus if needed, test on CDJ/XDJ', 'Performance: quantize 1 beat, slip mode, beat FX echo 1/2, release FX vinyl brake']
AUTOMATION=['My Tag: acid, vocal, tool, acapella; rating for proven floor tracks', 'History to playlist after gig, backup collection XML + database', 'Sync manager only after backup, never format USB without copy']
CHECKLIST=['Test USB on second player', 'Check grids on top 20 tracks', 'Carry backup USB and headphones']
def handler(req):
    beat=round(60000/max(req.bpm,1))
    return SupplementResponse(summary=f"{NAME} — half price, 3 credits. Goal: {req.goal}. Genre {req.genre} at {req.bpm} BPM (one beat = {beat} ms), level {req.level}" + (f", platform {req.platform}." if req.platform else "."),
        presets=PRESETS, workflow=WORKFLOW, automation=AUTOMATION, checklist=CHECKLIST,
        note="Half-price supplement: presets, workflow and automation plan for Rekordbox only. It does not install binary plugins, control software/devices in real time, or replace licensed tools; apply the values in your own licensed setup.")
def desde_texto(texto):
    if texto.strip().startswith("{"):
        req=SupplementRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=SupplementRequest(goal=kv.get("goal","build the show faster"),genre=kv.get("genre","dubstep"),bpm=int(float(kv.get("bpm",140))),level=kv.get("level","producer"),platform=kv.get("platform",""))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🧩 {NAME} — 3 credits (half price)\n"+r.summary+sec("Presets",r.presets)+sec("Workflow",r.workflow)+sec("Automation",r.automation)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='goal=prepare USB crates hot cues and grid, genre=dubstep, bpm=140, level=producer, platform=rekordbox 7'
agent=Agent(name="pofi-rekordbox-supplement",description="Half price POFI Rekordbox Supplement for Rekordbox: presets, workflow, automation and checklist. Plan/presets/steps only, no binary plugins, no real-time control. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['rekordbox',"supplement","presets","automation","half price","pofi"]})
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
structured=Protocol(name="pofi-rekordbox-supplement-structured",version="1.0.0")
@structured.on_message(SupplementRequest,replies={SupplementResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
