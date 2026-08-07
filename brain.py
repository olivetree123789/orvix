import json
import os
import datetime
import random
from ddgs import DDGS

from language import detect_language
from memory import load_memory, save_memory


# =====================================
# ORVIX X BRAIN v2.0
# Created by Oliver Komasara
# =====================================


AI_NAME = "ORVIX"
CREATOR = "Oliver Komasara"


# =====================================
# Memory System
# =====================================

memory = load_memory()


# Make sure old memory files still work

if "name" not in memory:
    memory["name"] = ""

if "facts" not in memory:
    memory["facts"] = {}

if "learned_answers" not in memory:
    memory["learned_answers"] = {}

if "web_memory" not in memory:
    memory["web_memory"] = {}



# =====================================
# Knowledge System
# =====================================

KNOWLEDGE_FILE = "knowledge.json"


def load_knowledge():

    if os.path.exists(KNOWLEDGE_FILE):

        try:

            with open(
                KNOWLEDGE_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except:

            pass


    return {
        "entries": []
    }



knowledge = load_knowledge()# Built-in ORVIX knowledge

builtin_knowledge = {

    "co to jest ai":
    "Sztuczna inteligencja (AI) to technologia, która pozwala komputerom uczyć się, analizować informacje, rozwiązywać problemy i wykonywać zadania, które wcześniej wymagały ludzkiej inteligencji.",

    "what is ai":
    "Artificial Intelligence (AI) is technology that allows computers to learn, analyze information, solve problems, and perform tasks that normally require human intelligence.",

    "stolica polski":
    "Stolicą Polski jest Warszawa.",

    "capital of poland":
    "The capital of Poland is Warsaw."

}



def search_knowledge(question):

    question = question.lower()


    for entry in knowledge.get("entries", []):

        keywords = entry.get(
            "keywords",
            []
        )


        for word in keywords:

            if word.lower() in question:

                return entry.get(
                    "answer",
                    ""
                )


    return None



# =====================================
# Personality
# =====================================

def orvix_intro(language):

    if language == "pl":

        return (
            "Cześć! Jestem ORVIX, "
            "stworzony przez Olivera Komasarę."
        )

    else:

        return (
            "Hello! I am ORVIX, "
            "created by Oliver Komasara."
        )



# =====================================
# Basic Answers
# =====================================

def basic_response(text, language):

    text = text.lower()



    # Greetings

    if any(word in text for word in [
        "hello",
        "hi",
        "hey"
    ]):

        return (
            "Hello! How can I help?"
            if language == "en"
            else
            "Cześć! Jak mogę pomóc?"
        )



    if any(word in text for word in [
        "cześć",
        "czesc",
        "hej",
        "witaj"
    ]):

        return (
            "Witaj! Jak mogę pomóc?"
            if language == "pl"
            else
            "Hello! How can I help?"
        )



    # About ORVIX

    if "who are you" in text or "kim jesteś" in text:

        if language == "pl":

            return (
                "Jestem ORVIX, "
                "osobisty AI stworzony przez Olivera Komasarę."
            )

        else:

            return (
                "I am ORVIX, "
                "a personal AI created by Oliver Komasara."
            )



    return None



# =====================================
# User Memory
# =====================================

def memory_response(text, language):

    text_lower = text.lower()



    # Save name

    if (
        "my name is" in text_lower
        or "mam na imię" in text_lower
        or "mam na imie" in text_lower
    ):


        if "my name is" in text_lower:

            name = text_lower.split(
                "my name is"
            )[1].strip()


        else:

            name = (
                text_lower
                .replace("mam na imię", "")
                .replace("mam na imie", "")
                .strip()
            )


        memory["name"] = name.title()

        save_memory(memory)


        if language == "pl":

            return (
                f"Miło Cię poznać, {memory['name']}!"
            )

        else:

            return (
                f"Nice to meet you, {memory['name']}!"
            )



    # Ask name

    if (
        "what is my name" in text_lower
        or "jak mam na imię" in text_lower
        or "jak mam na imie" in text_lower
    ):


        if memory["name"]:

            if language == "pl":

                return (
                    f"Masz na imię {memory['name']}."
                )

            else:

                return (
                    f"Your name is {memory['name']}."
                )


    return None# =====================================
# Learning System
# =====================================

def teach_response(text, language):

    text_lower = text.lower()


    if text_lower.startswith("teach "):

        data = text[6:]


        if "=" in data:

            question, answer = data.split(
                "=",
                1
            )


            question = question.strip().lower()
            answer = answer.strip()


            memory["learned_answers"][question] = answer

            save_memory(memory)


            if language == "pl":

                return (
                    "Dziękuję! Nauczyłem się czegoś nowego."
                )

            else:

                return (
                    "Thank you! I learned something new."
                )


    return None




def learned_response(text):

    text_lower = text.lower()


    for question, answer in memory["learned_answers"].items():

        if question in text_lower:

            return answer


    return None



# =====================================
# Web Search System
# =====================================

def clean_web_text(text):

    if not text:
        return ""


    text = text.replace(
        "\n",
        " "
    )


    words = text.split()


    return " ".join(words)



def web_search(query):

    try:

        results = DDGS().text(
            query,
            max_results=5
        )


        best = None
        score_best = 0


        important = query.lower().split()


        for result in results:

            title = result.get(
                "title",
                ""
            )

            body = result.get(
                "body",
                ""
            )


            combined = (
                title + " " + body
            ).lower()


            score = 0


            for word in important:

                if word in combined:

                    score += 1



            # Prefer pages with useful words

            if score > score_best:

                score_best = score

                best = body



        if best:

            return clean_web_text(best)


    except Exception:

        return None



    return None




# =====================================
# Web Memory
# =====================================

def web_memory_response(question):

    question = question.lower()


    if question in memory["web_memory"]:

        return memory["web_memory"][question]


    return None



def save_web_memory(question, answer):

    memory["web_memory"][question.lower()] = answer

    save_memory(memory)# =====================================
# Main ORVIX Brain
# =====================================

def answer(text):

    if not text:
        return ""


    language = detect_language(text)


    # -----------------------------
    # Basic personality
    # -----------------------------

    response = basic_response(
        text,
        language
    )

    if response:
        return response



    # -----------------------------
    # Memory
    # -----------------------------

    response = memory_response(
        text,
        language
    )

    if response:
        return response



    # -----------------------------
    # Learning
    # -----------------------------

    response = teach_response(
        text,
        language
    )

    if response:
        return response



    response = learned_response(
        text
    )

    if response:

        return response



    # -----------------------------
    # Knowledge Database
    # -----------------------------

    response = search_knowledge(
        text
    )

    if response:

        return response



    # -----------------------------
    # Web Memory
    # -----------------------------

    response = web_memory_response(
        text
    )

    if response:

        if language == "pl":

            return (
                "Pamiętam z internetu:\n\n"
                + response
            )

        else:

            return (
                "I remember from the web:\n\n"
                + response
            )



    # -----------------------------
    # Web Search
    # -----------------------------

    web_answer = web_search(
        text
    )


    if web_answer:


        # Make answer shorter

        sentences = web_answer.split(".")


        short_answer = ".".join(
            sentences[:3]
        )


        if not short_answer.endswith("."):

            short_answer += "."


        if len(short_answer) > 500:

            short_answer = (
                short_answer[:500]
                + "..."
            )


        save_web_memory(
            text,
            short_answer
        )


        if language == "pl":

            return (
                "Znalazłem:\n\n"
                + short_answer
            )


        else:

            return (
                "I found:\n\n"
                + short_answer
            )



    # -----------------------------
    # Unknown
    # -----------------------------

    if language == "pl":

        return (
            "Jeszcze tego nie wiem. "
            "Możesz mnie tego nauczyć."
        )


    else:

        return (
            "I don't know that yet. "
            "You can teach me."
        )