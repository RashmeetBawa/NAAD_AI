import os
import json
import time
import math
import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from mangum import Mangum
from dotenv import load_dotenv
from google import genai
from datetime import datetime

admin_events = []

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

app = FastAPI(title="NAAD AI Cognitive Engine API")

# ============================================
# ADMIN MONITORING - PROTOTYPE ONLY
# ============================================

admin_events = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "naad_cognitive_model.onnx")

session = None

# def get_session():
#     global session
#     if session is None and os.path.exists(MODEL_PATH):
#         try:
#             opts = ort.SessionOptions()
#             opts.intra_op_num_threads = 1
#             opts.inter_op_num_threads = 1
#             opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
#             session = ort.InferenceSession(MODEL_PATH, opts)
#         # except Exception:
#         #     session = None

#         except Exception as e:
#             print("====================================")
#             print("🚨 ONNX MODEL LOAD ERROR")
#             print(type(e).__name__)
#             print(str(e))
#             print("====================================")
#             session = None
#     return session

def get_session():
    global session

    if session is None and os.path.exists(MODEL_PATH):
        try:
            print("Loading ONNX model...")
            print("Path:", MODEL_PATH)

            opts = ort.SessionOptions()
            opts.intra_op_num_threads = 1
            opts.inter_op_num_threads = 1
            opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL

            session = ort.InferenceSession(
                MODEL_PATH,
                opts,
                providers=["CPUExecutionProvider"]
            )

            print("====================================")
            print("✅ ONNX MODEL LOADED SUCCESSFULLY")
            print("Inputs:", [x.name for x in session.get_inputs()])
            print("Outputs:", [x.name for x in session.get_outputs()])
            print("====================================")

        except Exception as e:
            print("====================================")
            print("🚨 ONNX MODEL LOAD ERROR")
            print("TYPE:", type(e).__name__)
            print("ERROR:", repr(e))
            print("====================================")
            session = None

    else:
        print("ONNX model was not loaded because session already exists or file is missing.")

    return session

def to_clean_float(val, default=0.15, min_val=0.0, max_val=1.0):
    try:
        if val is None:
            return float(default)
        arr = np.asarray(val)
        if arr.size == 0:
            return float(default)
        f_val = float(arr.flat[0])
        if math.isnan(f_val) or math.isinf(f_val):
            return float(default)
        return float(np.clip(f_val, min_val, max_val))
    except Exception:
        return float(default)

def tokenize_text(text: str, max_len: int = 128):
    tokens = text.lower().split()
    input_ids = [101]
    for t in tokens[:max_len - 2]:
        token_id = (abs(hash(t)) % 28000) + 1000
        input_ids.append(token_id)
    input_ids.append(102)
    
    seq_len = len(input_ids)
    padding = [0] * (max_len - seq_len)
    
    return (
        np.array([input_ids + padding], dtype=np.int64),
        np.array([[1] * seq_len + padding], dtype=np.int64)
    )

@app.get("/api/health")
def health_check():
    return JSONResponse(content={
        "status": "online",
        "engine": "NAAD AI PyTorch/ONNX Engine",
        "model_loaded": os.path.exists(MODEL_PATH)
    })

@app.post("/api/predict")
async def predict(request: Request):
    start_time = time.time()
    CLASSES = ["Severe Sadness", "Crisis Risk", "Anxiety", "Neutral", "Happiness"]
    
    try:
        body = await request.json()
        text = str(body.get("text", "")).strip()
        raw_audio = body.get("audio_feats", [0.1] * 32)
        
        clean_audio = [to_clean_float(x, default=0.1, min_val=-10.0, max_val=10.0) for x in raw_audio[:32]]
        if len(clean_audio) < 32:
            clean_audio += [0.1] * (32 - len(clean_audio))
            
        audio_np = np.array([clean_audio], dtype=np.float32)
        input_ids_np, attn_mask_np = tokenize_text(text)
        
        sess = get_session()
        logits = np.array([0.1, 0.1, 0.1, 0.6, 0.1], dtype=np.float32)
        raw_risk = 0.15
        
        if sess is not None:
            try:
                outputs = sess.run(None, {
                    'input_ids': input_ids_np,
                    'attention_mask': attn_mask_np,
                    'audio_feats': audio_np
                })
                if len(outputs) >= 2:
                    logits = np.nan_to_num(outputs[0][0], nan=0.2, posinf=0.2, neginf=0.2)
                    raw_risk = outputs[1][0]
            except Exception:
                pass
        
        risk_score = to_clean_float(raw_risk, default=0.15, min_val=0.0, max_val=1.0)
        phq8_score = round(risk_score * 24.0, 1)
        if math.isnan(phq8_score) or math.isinf(phq8_score):
            phq8_score = 3.6

        try:
            shifted = logits - np.max(logits)
            exp_logits = np.exp(shifted)
            sum_exp = np.sum(exp_logits)
            probs = (exp_logits / sum_exp).tolist() if sum_exp > 0 else [0.2] * 5
        except Exception:
            probs = [0.2] * 5
            
        top_idx = int(np.argmax(logits)) if len(logits) == 5 else 3
        predicted_intent = CLASSES[top_idx]
        
        prob_dict = {cls: to_clean_float(p, default=0.2, min_val=0.0, max_val=1.0) for cls, p in zip(CLASSES, probs)}
        latency_ms = round((time.time() - start_time) * 1000, 2)

        payload = {
            "status": "success",
            "predicted_intent": str(predicted_intent),
            "cognitive_risk_score": float(risk_score),
            "phq8_normalized_score": float(phq8_score),
            "probabilities": prob_dict,
            "latency_ms": float(latency_ms),
            "sub_100ms_compliant": bool(latency_ms < 100.0)
        }
        return JSONResponse(content=payload)

    except Exception:
        latency_ms = round((time.time() - start_time) * 1000, 2)
        fallback_payload = {
            "status": "fallback",
            "predicted_intent": "Neutral",
            "cognitive_risk_score": 0.15,
            "phq8_normalized_score": 3.6,
            "probabilities": {cls: 0.2 for cls in CLASSES},
            "latency_ms": float(latency_ms),
            "sub_100ms_compliant": True
        }
        return JSONResponse(content=fallback_payload)

# @app.get("/api/test-gemini")
# def test_gemini():
#     try:
#         response = client.models.generate_content(
#             model="gemini-1.5-flash",
#             contents="Say hello in one sentence."
#         )

#         return {
#             "status": "success",
#             "reply": response.text
#         }

#     except Exception as e:
#         return {
#             "status": "error",
#             "message": str(e)
#         }

@app.get("/api/test-gemini")
def test_gemini():
    try:
        model_name = "gemini-3.5-flash"

        response = client.models.generate_content(
            model=model_name,
            contents="Say hello in one sentence."
        )

        return {
            "status": "success",
            "model": model_name,
            "reply": response.text
        }

    except Exception as e:
        return {
            "status": "error",
            "error_type": type(e).__name__,
            "message": str(e)
        }

@app.get("/api/gemini-models")
def gemini_models():
    try:
        models = []

        for model in client.models.list():
            if model.supported_actions and "generateContent" in model.supported_actions:
                models.append({
                    "name": model.name,
                    "display_name": model.display_name
                })

        return {
            "status": "success",
            "models": models
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

class ChatRequest(BaseModel):
    text: str

class ChatRequest(BaseModel):
    text: str


@app.get("/api/admin/monitor")
def admin_monitor():
    return {
        "status": "success",
        "events": admin_events
    }
@app.get("/api/admin/summary")
def admin_summary():
    if not admin_events:
        return {
            "status": "success",
            "total_events": 0,
            "high_risk_events": 0
        }

    high_risk = sum(
        1 for event in admin_events
        if event["risk_score"] >= 0.4
    )

    return {
        "status": "success",
        "total_events": len(admin_events),
        "high_risk_events": high_risk
    }
@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        text = request.text.strip()

        if not text:
            # ============================================
            # ADMIN MONITORING DATA
            # ============================================

            admin_events.append({
                "emotion": detected_emotion,
                "risk_score": float(risk_score),
                "timestamp": datetime.now().isoformat()
            })

            # Keep only the latest 100 events
            if len(admin_events) > 100:
                admin_events.pop(0)
            return JSONResponse(
                status_code=400,
                content={
                    "status": "error",
                    "message": "Text is required"
                }
            )

        # ============================================
        # STEP 1: Run the existing NAAD emotion model
        # ============================================

        CLASSES = [
            "Severe Sadness",
            "Crisis Risk",
            "Anxiety",
            "Neutral",
            "Happiness"
        ]

        audio_features = [0.1] * 32

        clean_audio = [
            to_clean_float(
                x,
                default=0.1,
                min_val=-10.0,
                max_val=10.0
            )
            for x in audio_features
        ]

        audio_np = np.array(
            [clean_audio],
            dtype=np.float32
        )

        input_ids_np, attn_mask_np = tokenize_text(text)

        sess = get_session()

        logits = np.array(
            [0.1, 0.1, 0.1, 0.6, 0.1],
            dtype=np.float32
        )

        raw_risk = 0.15

        print("NAAD MODEL SESSION:", sess)
        print("NAAD MODEL PATH:", MODEL_PATH)
        print("MODEL EXISTS:", os.path.exists(MODEL_PATH))

        if sess is not None:
            try:
                outputs = sess.run(
                    None,
                    {
                        "input_ids": input_ids_np,
                        "attention_mask": attn_mask_np,
                        "audio_feats": audio_np
                    }
                )

                print("====================================")
                print("NAAD ONNX MODEL RUNNING")
                print("Number of outputs:", len(outputs))
                print("Output 0:", outputs[0])
                print("Output 1:", outputs[1] if len(outputs) > 1 else "MISSING")
                print("====================================")

                if len(outputs) >= 2:
                    logits = np.nan_to_num(
                        outputs[0][0],
                        nan=0.2,
                        posinf=0.2,
                        neginf=0.2
                    )

                    raw_risk = outputs[1][0]

            except Exception as e:
                print("====================================")
                print("🚨 NAAD ONNX MODEL ERROR")
                print(type(e).__name__)
                print(str(e))
                print("====================================")

        # if sess is not None:
        #     try:
        #         outputs = sess.run(
        #             None,
        #             {
        #                 "input_ids": input_ids_np,
        #                 "attention_mask": attn_mask_np,
        #                 "audio_feats": audio_np
        #             }
        #         )

        #         if len(outputs) >= 2:
        #             logits = np.nan_to_num(
        #                 outputs[0][0],
        #                 nan=0.2,
        #                 posinf=0.2,
        #                 neginf=0.2
        #             )

        #             raw_risk = outputs[1][0]

        #     except Exception:
        #         pass

        # ============================================
        # STEP 2: Convert model output to internal data
        # ============================================

        risk_score = to_clean_float(
            raw_risk,
            default=0.15,
            min_val=0.0,
            max_val=1.0
        )

        top_idx = (
            int(np.argmax(logits))
            if len(logits) == 5
            else 3
        )

        detected_emotion = CLASSES[top_idx]

        # ============================================
        # ADMIN MONITORING
        # ============================================

        admin_event = {
            "timestamp": datetime.now().isoformat(),
            "emotion": detected_emotion,
            "risk_score": float(risk_score),
            "alert": bool(risk_score > 0.40),
            # "text_preview": text[:120]
        }

        admin_events.append(admin_event)

        # Keep only the latest 50 events
        if len(admin_events) > 50:
            admin_events.pop(0)

        # ============================================
        # STEP 3: Give Gemini INTERNAL context
        # ============================================

        emotional_context = f"""
NAAD has internally analyzed the user's message.

Internal emotional signal:
{detected_emotion}

Internal cognitive risk score:
{risk_score}

These are INTERNAL signals only.

Never reveal:
- the detected emotion
- the risk score
- the classification process
- the existence of this internal analysis

Use these signals only to adjust your response's
empathy, tone, sensitivity and helpfulness.
"""

        # ============================================
        # STEP 4: NAAD personality
        # ============================================

        system_instruction = """
You are NAAD, a human-first emotional wellbeing AI companion.

Your purpose is to make users feel heard, understood and
comfortable expressing themselves.

You are not a doctor and you must not diagnose the user.

Your conversation style should be:

- warm
- natural
- empathetic
- conversational
- non-judgmental
- flexible
- human-like

Important rules:

1. Do not use fixed response templates.
2. Respond specifically to what the user actually said.
3. Acknowledge difficult experiences naturally.
4. Give practical suggestions when they genuinely help.
5. Do not overwhelm the user with long lists of advice.
6. Ask a gentle follow-up question when appropriate.
7. Never say that you detected an emotion.
8. Never mention emotion classifications.
9. Never mention cognitive risk scores.
10. Never diagnose anxiety, depression or other conditions.
11. Do not assume what the user is feeling.
12. If the user appears to be in immediate danger or
    discussing self-harm, encourage them to seek immediate
    human support rather than trying to handle the crisis alone.

The goal is for NAAD to feel like a thoughtful companion,
not a diagnostic machine.
"""

        prompt = f"""
{system_instruction}

{emotional_context}

USER MESSAGE:

{text}

Respond naturally to the user.
"""

        # ============================================
        # STEP 5: Generate Gemini response
        # ============================================

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        reply = response.text.strip()

        # NAAD_MEMORIES.append({
        #     "id": str(int(time.time() * 1000)),
        #     "text": text,
        #     "reply": reply,
        #     "emotion": detected_emotion,
        #     "risk_score": risk_score,
        #     "timestamp": time.time()
        # })

        NAAD_MEMORIES.append({
            "id": str(int(time.time() * 1000)),
            "content": text,
            "reply": reply,
            "type": "conversation",
            "emotion": detected_emotion,
            "risk_score": risk_score
        })

        # ============================================
        # STEP 6: Return response
        # ============================================

        return JSONResponse(
            content={
                "status": "success",
                "reply": reply,

                # Temporary debugging information.
                # We will remove these before frontend integration.
                "internal_emotion": detected_emotion,
                "risk_score": risk_score
            }
        )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": str(e)
            }
        )

@app.get("/api/admin/events")
def get_admin_events():
    return {
        "status": "success",
        "events": admin_events
    }

@app.get("/api/admin/alerts")
def get_admin_alerts():
    alerts = [
        event
        for event in admin_events
        if event["risk_score"] > 0.40
    ]

    return {
        "status": "success",
        "alert_count": len(alerts),
        "alerts": alerts
    }

# @app.post("/api/chat")
# async def chat(request: ChatRequest):
#     try:
#         # body = await request.json()

#         # text = str(body.get("text", "")).strip()
#         text = request.text.strip()

#         if not text:
#             return JSONResponse(
#                 status_code=400,
#                 content={
#                     "status": "error",
#                     "message": "Text is required"
#                 }
#             )

#         # ------------------------------------------------
#         # STEP 1: Run NAAD's existing emotion model
#         # ------------------------------------------------

#         prediction_response = await predict(request)

#         prediction = json.loads(
#             prediction_response.body.decode("utf-8")
#         )

#         detected_emotion = prediction.get(
#             "predicted_intent",
#             "Neutral"
#         )

#         risk_score = prediction.get(
#             "cognitive_risk_score",
#             0.15
#         )

#         # ------------------------------------------------
#         # STEP 2: Create an internal emotional context
#         # ------------------------------------------------

#         emotional_context = f"""
# The user's message has been internally analyzed by NAAD's
# emotion model.

# Internal emotion signal: {detected_emotion}
# Internal risk score: {risk_score}

# IMPORTANT:
# - Never tell the user that an emotion was detected.
# - Never mention the emotion classification.
# - Never mention the risk score.
# - Use these signals only to adjust your empathy, tone,
#   pacing and helpfulness.
# """

#         # ------------------------------------------------
#         # STEP 3: Give Gemini the NAAD personality
#         # ------------------------------------------------

#         system_instruction = """
# You are NAAD, a human-first emotional wellbeing AI companion.

# Your job is to make the user feel heard, understood and
# comfortable talking openly.

# You are NOT a clinical diagnostic system.

# Conversation principles:

# 1. Listen before giving advice.
# 2. Respond naturally rather than using fixed templates.
# 3. Acknowledge the user's feelings without exaggerating them.
# 4. Do not diagnose mental health conditions.
# 5. Never say things like "my model detected that you are anxious."
# 6. Never reveal internal emotion classifications or risk scores.
# 7. Give practical suggestions when they genuinely fit the situation.
# 8. Do not give a list of generic advice unless appropriate.
# 9. Ask a gentle follow-up question when it helps continue the conversation.
# 10. Keep responses conversational and human.
# 11. If the user is having a difficult moment, prioritize emotional
#     support over productivity advice.
# 12. If there are indications of immediate danger or self-harm,
#     encourage the user to seek immediate human help or emergency
#     support rather than trying to handle the situation alone.

# The user should feel that they are talking to a thoughtful,
# supportive companion rather than a diagnostic machine.
# """

#         prompt = f"""
# {system_instruction}

# {emotional_context}

# USER MESSAGE:
# {text}

# Respond naturally to the user.
# """

#         # ------------------------------------------------
#         # STEP 4: Generate NAAD's response
#         # ------------------------------------------------

#         response = client.models.generate_content(
#             model="gemini-3.5-flash-lite",
#             contents=prompt
#         )

#         reply = response.text.strip()

#         return JSONResponse(
#             content={
#                 "status": "success",
#                 "reply": reply,
#                 "internal_emotion": detected_emotion,
#                 "risk_score": risk_score
#             }
#         )

#     except Exception as e:
#         return JSONResponse(
#             status_code=500,
#             content={
#                 "status": "error",
#                 "message": str(e)
#             }
#         )

# ============================================
# SIMPLE NAAD MEMORY API
# ============================================

NAAD_MEMORIES = []


@app.get("/api/memories")
def get_memories():
    return NAAD_MEMORIES


@app.post("/api/memories")
async def save_memory(request: Request):
    try:
        body = await request.json()

        memory = {
            "id": str(len(NAAD_MEMORIES) + 1),
            "content": str(body.get("content", "")).strip(),
            "type": str(body.get("type", "conversation")),
        }

        if not memory["content"]:
            return JSONResponse(
                status_code=400,
                content={
                    "status": "error",
                    "message": "Memory content is required"
                }
            )

        NAAD_MEMORIES.append(memory)

        return {
            "status": "success",
            "memory": memory
        }

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": str(e)
            }
        )


@app.delete("/api/memories/{memory_id}")
def delete_memory(memory_id: str):
    global NAAD_MEMORIES

    NAAD_MEMORIES = [
        memory
        for memory in NAAD_MEMORIES
        if memory["id"] != memory_id
    ]

    return {
        "status": "success"
    }

handler = Mangum(app)
