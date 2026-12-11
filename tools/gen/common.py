import json, os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "catalogue", "data")
def save(name, entries):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=1, ensure_ascii=False)
    print(name, len(entries))

AR = {"topic": "Attack rating roll",
      "xr_section": "Scenarios, Using Attack Ratings (XR p.78)",
      "xr_text": "have each player roll a number of D6 equal to their fleet's attack rating and choose the best individual dice score",
      "effect": "The source rolls one die and adds the attack rating. Under XR the attack rating is the number of dice. The two methods favour high-rating fleets very differently (a Corsair Eldar fleet adds 4 to one die instead of taking the best of four)."}
ADM = {"topic": "Admiral, Flagship and Bridge Smashed",
       "xr_section": "s.5 Fleet Commanders; booklet ruling on Bridge Smashed",
       "source_text": "If the ship an Admiral is appointed to suffers a Bridge Smashed critical hit, the Admiral counts as having been killed for all Secondary Objectives tied the Admiral's demise or survival.",
       "xr_text": "Fleet commander re-rolls are lost if the commander's ship suffers Bridge Smashed or is destroyed.",
       "effect": "Compatible in spirit. XR calls the character a fleet commander, not an Admiral. The framework applies to the Secondary Objectives only; VP for the commander's ship follow s.38 as normal."}
FRAME = {"topic": "Tournament framework",
         "source_text": "Sub-plots, Adeptus Mechanicus' Quest for Knowledge included, are not active.",
         "xr_text": "each player (starting with the attacker) may choose whether or not to generate a sub-plot.",
         "xr_section": "Scenarios, Sub-Plots (XR p.80)",
         "effect": "The framework (1250pt limit, Battle Points, no sub-plots) is a tournament layer outside XR. Outside a tournament the supplement would need a decision on whether to keep it."}
