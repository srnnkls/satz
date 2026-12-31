---
description: drafts
params:
  min-words: 300
data:
  det: [the, a, an, each, every, this, that, its, their, our, your, one, another, any]
  core: [carries, refuses, answers, says, asks, decides, judges, speaks, sits, stands, lands, survives, pays, earns, buys, wins, loses, hands, guards, lives, rests, settles, kills, picks]
  wide: [keeps, holds, stays, reaches, draws, touches, owns, hides]
  person: [who, user, developer, reader, author, maintainer, person, team, reviewer, contributor, engineer, customer, admin, administrator, operator, programmer, writer, client, company, someone, anyone, everyone, nobody, one, community, student, researcher, owner, human, he, she, it, you, agent, manager, group, vendor, member, player, caller, man, woman, child, attacker, visitor, buyer, seller, guest, teacher, which, that, what, partner, organization, government, court, law]
  core-act: ["{det} ... {core}"]
  core-person: ["{person} {core}"]
  wide-act: ["{det} ... {core}", "{det} ... {wide}"]
  wide-person: ["{person} {core}", "{person} {wide}"]
---
# Drafts
```sq
(rule core :message "x" (sentence :prose (phrase "core-act") :prose (not (phrase "core-person"))) @s)
(rule wide :message "x" (sentence :prose (phrase "wide-act") :prose (not (phrase "wide-person"))) @s)
(rule own-poss :message "x" (sentence :prose #"\w's own [a-z]") @s)
(rule own-its :message "x" (sentence :prose #"(?i)\b(?:its|their) own [a-z]") @s)
(rule echo5 :message "x" (sentence :carry (>= 1) :prosewords (>= 5)) @s)
(rule echo7 :message "x" (sentence :carry (>= 0.8) :prosewords (>= 7)) @s)
(rule head-echo :message "x" (section > (heading) . (paragraph . (sentence :carry (>= 1) :prosewords (>= 3)) @s)))
(rule nothing-subj :message "x" (sentence :prose #"(?i)(?:^|[;:,—–] |\b(?:and|but|because|so|that|which|where|when|if|since|while|as) )(?:nothing|nobody|none|neither)(?: [a-z-]+){0,3}? (?:is|are|was|were|can|will|has|have|does|should|needs|[a-z]+[^s'i]s)\b") @s)
(rule no-subj :message "x" (sentence :prose #"(?i)(?:^|[;:,—–] |\b(?:and|but|because|so|that|which|where|when|if|since|while|as) )no [a-z-]+(?: [a-z-]+){0,2}? (?:is|are|was|were|can|will|has|have|does|should|needs|[a-z]+[^s'i]s)\b") @s)
(rule so2 :message "x" (sentence :prose #"(?i)\w, so (?:the|a|an|it|it's|its|they|they're|their|you|you're|your|we|we're|our|i|this|these|those|no|nothing|each|every|any|all|both|only|one|there|there's|[a-z]+ing|[a-z]+[^s]s|[a-z]+-[a-z]+)\b") @s)
(rule cleft-what :message "x" (sentence :prose #"\b(?:is|are|was|were|'s) what (?:makes?|made|lets?|keeps?|kept|gives?|gave|tells?|allows?|allowed|turns?|turned|sets?|separates?|distinguishes|decides?|decided|determines?|matters?|counts?|[a-z]+[^s]s)\b") @s)
(rule verdict :message "x" (sentence :prose #"^That(?: is|'s| was) (?:an?|the|not|what|where|how|also|exactly|just|only|all)\b") @s)
(rule comma-tail-appos :message "x" (sentence :prose #"(?: —| –) (?:an?|the|one) [^,;:—–()]{8,70}\.$") @s)
```
