"""Scene-by-scene data for the "Saying yes safely" video.

Each segment is one shot. `parts` are spoken lines (each voiced separately so
on-screen items can appear exactly when they are spoken). A part with
"silence" instead of "text" is a timed pause (used for question countdowns).
"""

VOICES = {
    "NARRATOR": ("bm_george", 1.0),
    "MARGARET": ("bf_alice", 0.92),
    "SAM": ("bm_lewis", 1.0),
    "AMIRA": ("bf_emma", 1.0),
}

SEGMENTS = [
    # Scene 1: hook
    {"scene": "door", "parts": [
        {"who": "SAM", "text": "Margaret, not today, love. Remember what happened last time? Let's get your paper delivered instead."}]},
    {"scene": "door_close", "parts": [
        {"who": "MARGARET", "text": "I've walked to that shop for thirty years."}]},
    {"scene": "freeze", "parts": [
        {"who": "NARRATOR", "text": "Sam is trying to keep Margaret safe. But has Sam just taken away something that makes her life worth living?"},
        {"who": "NARRATOR", "text": "In the next five minutes, you'll learn how a Lead Practitioner turns no, into yes, safely."}]},
    {"scene": "title", "parts": [{"silence": 3.0}]},

    # Scene 2: start with the person
    {"scene": "lounge", "step": 1, "parts": [
        {"who": "AMIRA", "text": "Margaret, tell me about the walk to the shop. What does it mean to you?"}]},
    {"scene": "lounge", "step": 1, "parts": [
        {"who": "MARGARET", "text": "It's my bit of independence. I see Raj at the till, I get my paper. I feel like me."}]},
    {"scene": "matters", "step": 1, "parts": [
        {"who": "NARRATOR", "text": "Step one. Start with what matters to the person, not with the risk."},
        {"who": "NARRATOR", "text": "For Margaret, this walk is about social contact,"},
        {"who": "NARRATOR", "text": "routine,"},
        {"who": "NARRATOR", "text": "exercise,"},
        {"who": "NARRATOR", "text": "and identity."},
        {"who": "NARRATOR", "text": "The Care Act's wellbeing principle asks us to weigh all of these, not just physical safety."}]},

    # Scene 3: assume capacity
    {"scene": "office", "step": 2, "parts": [
        {"who": "SAM", "text": "But her daughter says it's dangerous. Surely we can't let her?"}]},
    {"scene": "mca", "step": 2, "parts": [
        {"who": "NARRATOR", "text": "Step two. The Mental Capacity Act 2005 says we start by assuming a person has capacity."},
        {"who": "NARRATOR", "text": "And principle three is clear. A person is not to be treated as lacking capacity just because they make an unwise decision."}]},
    {"scene": "office", "step": 2, "parts": [
        {"who": "AMIRA", "text": "Margaret understands the risk. She's told us about her fall herself. Her family's views matter, but this is her decision."}]},

    # Question 1
    {"scene": "q1", "parts": [
        {"who": "NARRATOR", "text": "Question one. Margaret's daughter phones and asks the team to stop Margaret going out alone. What should the Lead Practitioner do first?"},
        {"who": "NARRATOR", "text": "A. Stop the walks until the family is happy."},
        {"who": "NARRATOR", "text": "B. Listen to the daughter, explain that Margaret has capacity, and plan with Margaret to reduce the risks."},
        {"who": "NARRATOR", "text": "C. Arrange a capacity assessment straight away."},
        {"silence": 6.0, "countdown": True}]},
    {"scene": "q1_reveal", "parts": [
        {"who": "NARRATOR", "text": "The answer is B. You respect the family's worries, keep Margaret at the centre, and move towards a shared plan."},
        {"who": "NARRATOR", "text": "Stopping the walks could restrict her rights. And an unwise choice on its own is no reason for a capacity assessment."}]},

    # Scene 4: name the real risks
    {"scene": "street", "step": 3, "parts": [
        {"who": "NARRATOR", "text": "Step three. Be specific about the risks. It's dangerous, isn't a risk assessment."},
        {"who": "NARRATOR", "text": "Walk the route. What exactly could go wrong?"},
        {"who": "NARRATOR", "text": "An uneven kerb."},
        {"who": "NARRATOR", "text": "A busy crossing."},
        {"who": "NARRATOR", "text": "Icy mornings."}]},
    {"scene": "street", "step": 3, "parts": [
        {"who": "MARGARET", "text": "That's where I tripped. I was rushing."}]},

    # Scene 5: reduce risk, keep choice
    {"scene": "split", "step": 4, "parts": [
        {"who": "NARRATOR", "text": "Step four. Agree measures that reduce the risk, without removing the choice."},
        {"who": "NARRATOR", "text": "Margaret chose to use the safer crossing,"},
        {"who": "NARRATOR", "text": "wear her pendant alarm,"},
        {"who": "NARRATOR", "text": "take her walking stick,"},
        {"who": "NARRATOR", "text": "and skip icy mornings."},
        {"who": "NARRATOR", "text": "Raj at the shop agreed to call if she doesn't arrive by ten."}]},
    {"scene": "leaving", "step": 4, "parts": [
        {"who": "MARGARET", "text": "Now that's a plan I can live with."}]},

    # Scene 6: record, review, coach
    {"scene": "careplan", "step": 5, "parts": [
        {"who": "NARRATOR", "text": "Step five. Record the decision, the risks, the agreed measures, and Margaret's own words. Then set a review date."},
        {"who": "NARRATOR", "text": "Good recording protects the person, and the team."}]},
    {"scene": "coach", "step": 5, "parts": [
        {"who": "AMIRA", "text": "Sam, your instinct to protect Margaret is a good one. What do you think stopping her would have cost her?"}]},
    {"scene": "coach", "step": 5, "parts": [
        {"who": "SAM", "text": "Her independence. Maybe her mood. Her fitness too."}]},
    {"scene": "coach", "step": 5, "parts": [
        {"who": "AMIRA", "text": "Exactly. Next time, bring me the risk, not the no, and we'll plan it together."}]},
    {"scene": "coach_card", "step": 5, "parts": [
        {"who": "NARRATOR", "text": "As a Lead Practitioner, part of your role is coaching. Ask questions that help colleagues reach the answer themselves, rather than just correcting them."}]},

    # Question 2
    {"scene": "q2", "parts": [
        {"who": "NARRATOR", "text": "Question two. Which of these is the best record of a positive risk-taking decision?"},
        {"who": "NARRATOR", "text": "A. Margaret insists on going out alone. Family informed."},
        {"who": "NARRATOR", "text": "B. Risk too high. Walks stopped for her safety."},
        {"who": "NARRATOR", "text": "C. Margaret's own words, the specific risks, the agreed measures, and a review date."},
        {"silence": 6.0, "countdown": True}]},
    {"scene": "q2_reveal", "parts": [
        {"who": "NARRATOR", "text": "The answer is C. It records what matters to her, the specific risks, the agreed measures, and when the plan will be reviewed."},
        {"who": "NARRATOR", "text": "Option A records the conflict, not the plan. Option B removes a choice from someone with capacity."}]},

    # Scene 7: recap and close
    {"scene": "recap", "parts": [
        {"who": "NARRATOR", "text": "Five steps to saying yes safely."},
        {"who": "NARRATOR", "text": "Start with the person."},
        {"who": "NARRATOR", "text": "Assume capacity."},
        {"who": "NARRATOR", "text": "Name the real risks."},
        {"who": "NARRATOR", "text": "Reduce the risk, keep the choice."},
        {"who": "NARRATOR", "text": "Record, review, and coach your team."}]},
    {"scene": "shop", "parts": [
        {"who": "NARRATOR", "text": "Safety matters. But a life with no risk is often a life with no meaning. Your job is to make both possible."}]},
    {"scene": "end", "parts": [
        {"who": "NARRATOR", "text": "Now take the short quiz. Then bring one real example from your workplace to your next day release session."},
        {"silence": 3.0}]},
]
