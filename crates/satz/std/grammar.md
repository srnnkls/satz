---
description: Who acts in a sentence, what it starts from and what it takes as known. Off until enabled.
default: off
params:
  min-words: 300
  min-places: 2
  acting-thing: {max: 0.75}
  trailing-so: {max: 2.25}
  absent-subject: {max: 1.5}
  unmet-noun: {max: 3}
data:
  # `{det} ... {act}` is a determiner, up to three words and the verb. `*s` is
  # a word that ends in "s", here a plural noun.
  acting: ["{det} ... {act}", "{det-plural} ... *s {act-plural}"]
  # The same verbs after a person, or after a word that hides who acts.
  person-acting: ["{person} {act}", "{person}s {act-plural}", "{person-plural} {act-plural}", "helps {act-plural}", "does {act-plural}"]
  act: [answers, asks, buys, carries, decides, draws, earns, guards, hides, holds, judges, keeps, kills, lands, lives, loses, owns, pays, picks, reaches, refuses, rests, says, settles, sits, speaks, stands, stays, survives, touches, wins]
  act-plural: [answer, ask, buy, carry, decide, draw, earn, guard, hide, hold, judge, keep, kill, land, lose, pay, pick, reach, refuse, rest, say, settle, sit, speak, stand, stay, survive, touch, win]
  det: [a, an, another, any, each, every, its, one, our, that, the, their, this, your]
  det-plural: [all, both, four, its, many, most, our, some, the, their, these, those, three, two, your]
  person: [admin, administrator, agent, anyone, attacker, author, buyer, caller, child, client, community, company, contributor, court, customer, developer, engineer, everyone, government, group, guest, he, human, it, law, maintainer, man, manager, member, nobody, one, operator, organization, owner, partner, person, player, programmer, reader, researcher, reviewer, seller, she, someone, student, teacher, team, that, user, vendor, visitor, what, which, who, woman, writer, you]
  person-plural: [children, companies, men, others, parties, people, women]
  # Nouns people write "the" before although nothing introduced them, from
  # human documentation written before 2022.
  familiar: [above, abstract, action, algorithm, alternative, answer, answers, application, argument, arguments, array, attribute, attributes, author, backend, background, basics, beginning, behavior, behaviour, benefits, best, block, blockchain, board, body, book, bottom, branch, browser, build, button, cache, calculation, call, callback, callbacks, caller, callers, capabilities, capability, case, cause, center, chain, change, changes, character, checkbox, children, chip, class, classpath, clause, client, code, codebase, colon, column, columns, command, community, comparison, compiler, compilers, complexity, component, components, computation, computations, computer, concept, concepts, condition, configuration, connection, connections, console, constant, constants, constraint, constraints, construct, constructor, constructors, container, content, contents, context, contrary, convention, conversion, core, course, crate, creation, data, database, debugger, decision, declaration, decoder, decorator, default, defaults, descriptions, design, destination, details, developer, dictionary, difference, differences, directive, directory, discussion, disk, display, distinction, distribution, document, documentation, domain, downside, easiest, ecosystem, editor, effect, effort, element, engine, entries, entry, environment, error, example, exception, executable, existing, expectation, expression, extension, failure, feature, field, fields, file, filename, filesystem, first, flag, folder, following, foreground, form, format, former, forum, fourth, framework, function, functionality, functions, future, game, goal, goals, grammar, header, heading, headings, heap, hierarchy, hood, host, hosts, idea, ideas, implementation, implicit, information, initializer, input, inputs, installation, installer, instance, instruction, instructions, intent, intention, interface, internet, interpreter, issue, item, kernel, keyboard, keys, keyword, language, last, latter, layout, leading, left, libraries, library, like, limit, line, link, linker, list, literature, location, lookup, loop, machine, macro, macros, maintainers, major, manual, marker, markup, meaning, meantime, members, menu, message, method, methods, middle, model, module, moment, month, name, names, namespace, network, next, notation, number, object, objects, operation, operator, opposite, optimizer, option, options, order, origin, original, other, others, outcome, output, package, page, parameter, parameters, parent, parser, part, parts, past, patch, path, pattern, payload, performance, plan, planner, platform, point, possibilities, prefix, previous, primary, problem, procedure, process, profile, program, programmer, project, prompt, properties, property, proposal, pros, protocol, purpose, queryset, question, queue, reader, reason, receiver, recommendation, record, reference, registry, relation, repo, repository, request, requirement, requirements, resources, response, rest, restriction, result, resulting, results, right, road, role, root, rule, rules, runtime, same, scene, scenes, schema, scheme, screen, script, second, section, sender, senders, sentence, server, session, setting, settings, setup, shell, side, sidebar, signature, signatures, simplest, site, situation, size, software, solution, source, spec, specification, stack, standard, start, statement, statements, steps, stream, string, struct, structure, style, styles, subject, submodule, surface, switch, symbol, symbols, syntax, system, table, target, task, tasks, technique, techniques, template, term, terminal, terms, tests, text, third, time, tool, toolchain, topic, trait, transaction, tree, trick, tutorial, type, types, unit, usage, user, username, utility, value, values, variable, view, viewport, views, webpage, webserver, website, wheel, wild, wire, word, words, work, world, years]
---

# Grammar

Rules about the relation between parts of a sentence: which subject takes which
verb, where a sentence starts, and which nouns a text takes as known. A word
list alone does not find these. `carries` is fine in "each rider carries water"
and a habit in "the response carries a header".

There is no parser behind them. A determiner in front and the `-s` of the verb
show most subjects, and the patterns read `:prose`, so code spans, markup and
double-quoted text are left out. They miss past tenses and
subjects without a determiner.

The first four rules report a habit: a file that does it at least twice, and
more often than 95 of 100 human documents. The last three report each place.

## acting-thing

A thing that does what people do: the gate refuses, the ledger says, the budget
buys. One such verb is a picture. As a habit it hides who acts and what happens,
since a config that decides may set a value, pick a file or fail.

```sq
(define (acting) (sentence :prose (phrase "acting") :prose (not (phrase "person-acting"))))
(rule acting-thing
  :message "a thing is the subject of a verb for people, a habit in this file ({@r.1} per 1,000 words); say what happens, or who does it"
  :at @m
  (file :prosewords (>= $min-words) :prosewords ?words
    (sentence :prose (phrase "acting") @m :prose (not (phrase "person-acting")))) @f
  (group @m @f ?words
    (rate [(acting)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The response carries two headers.
```

```md min-words=0 min-places=1 max=0
The second gate always refuses unsigned builds.
```

```md min-words=0 min-places=1 max=0
The two headers carry the same token.
```

### Passes

```md min-words=0 min-places=1 max=0
The response has two headers.
```

```md min-words=0 min-places=1 max=0
The new maintainer decides which patches to merge.
```

```md min-words=0 min-places=1 max=0
The two maintainers decide which patches to merge.
```

```md min-words=0 min-places=1 max=400
The response carries two headers.
```

## trailing-so

A consequence hung on the end of a sentence: "The key is cached, so the second
call is free." It explains a fact well once. In every other paragraph it
turns each statement into an argument, and many of the consequences are ones the
reader would have seen.

```sq
(define (consequence) (sentence :prose #"(?i)\w, so (?:the|a|an|it|it's|its|they|they're|their|you|you're|your|we|we're|our|i|this|these|those|no|nothing|each|every|any|all|both|only|one|there|there's|[a-z]+ing|[a-z]+[^s]s|[a-z]+-[a-z]+)\b"))
(rule trailing-so
  :message "the sentence ends on a consequence, a habit in this file ({@r.1} per 1,000 words); cut the ones a reader sees anyway, give the others a sentence"
  :at @s
  (file :prosewords (>= $min-words) :prosewords ?words (consequence) @s) @f
  (group @s @f ?words
    (rate [(consequence)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The key is cached, so the second call is free.
```

### Passes

```md min-words=0 min-places=1 max=0
The key is cached. The second call takes 2 ms.
```

```md min-words=0 min-places=1 max=0
Name the file after the module, so that both sort together.
```

```md min-words=0 min-places=1 max=400
The key is cached, so the second call is free.
```

## absent-subject

A sentence or clause about what nothing does: "nothing reads the file", "no job
waits". The reader has to turn it round to learn what does happen.

```sq
(define (absent) (sentence :prose #"(?i)(?:^|[;:,—–] |\b(?:and|but|because|so|that|which|where|when|if|since|while|as) )(?:nothing|nobody|none|neither|no [a-z-]+)(?: [a-z-]+){0,2} (?:is|are|was|were|can|will|has|have|does|should|needs|[a-z]+[^s'i]s)\b"))
(rule absent-subject
  :message "the subject is absent (nothing, no one, no X), a habit in this file ({@r.1} per 1,000 words); say what does happen"
  :at @s
  (file :prosewords (>= $min-words) :prosewords ?words (absent) @s) @f
  (group @s @f ?words
    (rate [(absent)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
Nothing reads the file after startup.
```

```md min-words=0 min-places=1 max=0
The pool is large, and no job waits.
```

### Passes

```md min-words=0 min-places=1 max=0
The server reads the file once, at startup.
```

```md min-words=0 min-places=1 max=400
Nothing reads the file after startup.
```

## unmet-noun

"The gate" in a text that has not mentioned a gate: the article says the reader
knows which one, and the text never said. The rule reads the file up to that
word, headings, tables and code included, and leaves out the nouns people treat
this way too, such as the browser or the caller. `familiar` in `[lint.data]`
adds those of a project.

```sq
(define (unmet ?noun) (sentence :prose #"\b[Tt]he (?<noun>[a-z]{4,})(?:[.,;:)!?]|$| (?:is|are|was|were|has|have|had|can|cannot|could|will|would|does|do|did|must|should|may|might|but|so|then|never|also|still|already|itself|themselves|if|when|because|before|after|while|once|unless|until)\b| [—–])" :prose (new ?noun "familiar")))
(rule unmet-noun
  :message "\"the {?noun}\", but the file has not mentioned one, a habit here ({@r.1} per 1,000 words); say which it is, or introduce it"
  :at @s
  (file :prosewords (>= $min-words) :prosewords ?words (unmet ?noun) @s) @f
  (group @s @f ?words ?noun
    (rate [(unmet ?other)] @f @r (> $max))
    (let @n (/ (* @r ?words) 1000) (> (- $min-places 0.5)))))
```

### Matches

```md min-words=0 min-places=1 max=0
The build stops here and waits for the gate.
```

### Passes

```md min-words=0 min-places=1 max=0
A gate checks each build. The build stops here and waits for the gate.
```

```md min-words=0 min-places=1 max=0
The page loads once the browser is ready.
```

## needless-own

"The parser's own table" says no more than "the parser's table", unless the text
sets it against someone else's.

```sq
(rule needless-own
  :message "\"own\" adds nothing after a possessive; cut it, or name what it is set against"
  :at @m
  (sentence :prose #"\w's own [a-z]" @m) @s)
```

### Matches

```md
Errors go to the parser's own table.
```

### Passes

```md
Errors go to the parser's table.
```

```md
Every parser has its own table.
```

## what-cleft

"The lock is what keeps the order": the verb arrives late, behind a frame that
only stresses it.

```sq
(rule what-cleft
  :message "the frame \"is what\" delays the verb; make its subject act, as in \"the lock keeps the order\""
  :at @m
  (sentence :prose #"\b(?:is|are|was|were|'s) what (?:allows?|brings?|carries|causes?|connects?|decides?|decided|determines?|distinguishes|drives?|forces?|gives?|gave|holds?|keeps?|kept|lets?|makes?|made|matters|prevents?|protects?|separates?|sets?|stops?|tells?|ties?|turns?)\b" @m) @s)
```

### Matches

```md
The lock is what keeps the order.
```

### Passes

```md
The lock keeps the order.
```

```md
This is what the parser returns.
```

## verdict-opener

A sentence that opens on "That is a" and passes judgement on the one before.
Readers of AI-written essays quote such sentences as bad more than twice as
often as others of the same length.

```sq
(rule verdict-opener
  :message "the sentence judges the one before; join the two, or cut the verdict"
  :at @m
  (sentence :prose #"^That (?:is|was) (?:an?|the|not|what|where|how|also|exactly|just|only|all)\b" @m) @s)
```

### Matches

```md
The cache is never cleared. That is a real limit.
```

### Passes

```md
The cache is never cleared, which limits it to small sites.
```

```md
That option is deprecated.
```
