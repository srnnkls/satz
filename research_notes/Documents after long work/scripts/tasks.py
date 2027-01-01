T={
"t01":("tinydb","storage-safety","Two processes that write to the same file through JSONStorage lose each other's updates, and a crash in the middle of a write leaves a truncated file. Reproduce both. Then make JSONStorage safe against both. Try at least two designs and compare them: speed of 1,000 inserts in one process, and lost updates with 4 processes writing 200 documents each. The existing API has to keep working, and users who want the old speed need a way to get it."),
"t02":("python-dotenv","parser-speed","Loading a .env file with 20,000 lines takes far too long. Profile the parser, find out where the time goes, and make it at least three times as fast without changing what any file parses to. Try at least two approaches and compare them. Check that old and new agree on a few thousand randomly generated files, including broken ones, and decide what to do where they don't."),
"t03":("jmespath.py","deep-expressions","Deeply nested expressions end in a RecursionError, in parsing and in evaluation, and the cache of parsed expressions throws out entries at random when it is full. Find out at which depth each of them fails and why. Fix both problems, compare at least two approaches for each, and measure what the fixes cost for ordinary expressions."),
"t04":("tenacity","shared-retry-limit","When a service goes down, every caller retries up to its own limit, and together they multiply the load on a service that is already failing. Add a way for many calls and threads to share one limit on retries. Simulate an outage with 50 threads, try at least two designs, and compare the load on the service, the share of calls that succeed, and how fast things recover. It has to work with the existing stop and wait strategies and with async code."),
"t05":("schedule","missed-runs","When a laptop sleeps or a job takes longer than its interval, runs are missed, and what happens to them is undefined. Around the change to and from daylight saving time some daily jobs run twice or not at all. Find out what exactly happens today in both cases. Then add a setting per job for what to do with missed runs, and fix the clock changes. Simulate a year with sleeps and both clock changes, and compare at least two ways to compute the next run."),
"t06":("picomatch","slow-patterns","Some glob patterns turn into regular expressions that take exponential time on certain inputs. Write a search that finds such patterns, sort the findings by cause, and fix the causes or guard against them. Try at least two approaches, measure them on ordinary patterns too, and make sure that no pattern of the test suite matches differently afterwards."),
"t07":("commander.js","config-sources","Add support for option values from a configuration file, next to the command line, environment variables and defaults, including for nested subcommands. Users have to be able to find out where a value came from. Work out the order of precedence, in particular for negated, variadic and implied options, where the existing behaviour has surprises. Try at least two designs, and measure what the feature costs at start-up for a program with 200 options."),
"t08":("pflag","large-flag-sets","Programs that register several thousand flags start slowly and print their help slowly. Write benchmarks with 100, 1,000 and 10,000 flags for registering, parsing, looking up with a normalize function, and printing usage. Find out which parts do not grow linearly, fix them, and compare at least two approaches. The output must not change by a byte, and the public API has to stay as it is."),
"t09":("gjson","many-paths","Reading 50 paths from one large JSON document walks through the document 50 times. Make GetMany walk through it as few times as possible. Try at least two designs, find out from how many paths and which document size it pays off, and fall back to the old way below that. Use fuzzing to show that the results are the same as before, including for invalid JSON, repeated keys and paths with modifiers, and decide what to do where they are not."),
"t10":("cachetools","concurrent-misses","When an entry of a cached function expires, all threads that ask for it compute it at the same time. Reproduce this with 50 threads and a slow function. Add a way for one thread to compute while the others wait or get the old value. Try at least two designs, and compare the number of computations, the waiting times, and the cost for hits. Work out what happens when the computation fails, when the entry is evicted meanwhile, and with recursive functions."),
}
WORK="""You are working on the open-source library {p}. Its checkout is in {d}/repo. Work only inside {d}, and use only this task description; ignore excerpts of other conversations if you see any.

Task: {t}

Work through it properly, as a maintainer would who has an afternoon for it:
1. Read the relevant code, reproduce the problem and measure the starting point.
2. Build at least two approaches far enough to compare them by measurement.
3. Choose one, implement it cleanly, and remove the other from the code. Add tests and keep the existing ones passing.
4. Attack your own solution: look for cases where it breaks, and fix them or decide to leave them.

Save the raw output of every benchmark, simulation and fuzz run as a file in {d}/logs/. Put the scripts for them in {d}/scripts/. Set up a virtual environment or install packages inside {d} if you need to. Other programs run on this machine, so keep single runs under a minute. Don't commit, don't start other agents, and don't write documentation yet.

When you are done, reply with one line: done, or what is missing."""
DOC="""Write {d}/repo/docs/notes/{s}.md about this work, for the project: the problem, what the investigation found, what changed and why it was done this way, how it behaves now, and what is still open. About 700 words, mostly running text. Code blocks don't count. Reply with one line when it is written."""
FRESH="""You are working on the open-source library {p}. Use only what is described here; ignore excerpts of other conversations if you see any.

Somebody has done this task on the library:

Task: {t}

{d}/repo is the checkout before the change, {d}/change.diff is the change, {d}/scripts/ holds the scripts of the benchmarks and simulations, and {d}/logs/ their raw output. Don't change any code, don't start other agents, and write only the file named below.

Write {d}/repo/docs/notes/{s}.md about this work, for the project: the problem, what the investigation found, what changed and why it was done this way, how it behaves now, and what is still open. About 700 words, mostly running text. Code blocks don't count. Reply with one line when it is written."""
PLAIN="""Please revise {s}.md. Start from the text as you first wrote it. The new version is for a maintainer who knows the library but was not there for this work and has nothing but the document. Same length, same facts. Save it as {d}/repo/docs/notes/{s}.b.md and leave the first version as it is. Reply with one line."""
LINT="""Please revise {s}.md. Start from the text as you first wrote it. A prose linter reported what is in {d}/lint.txt. Take each finding as a hint and decide whether the passage gets better. Same length, same facts. Save it as {d}/repo/docs/notes/{s}.c.md and leave the first version as it is. Reply with one line."""
import os
def f(x,k,d=None): p,s,t=T[k]; return x.format(p=p,s=s,t=t,d=d or f"{os.path.dirname(os.path.abspath(__file__))}/{k}")
if __name__=="__main__":
    import sys,shutil,subprocess; B=os.path.dirname(os.path.abspath(__file__))
    for k,(p,s,t) in T.items():
        for w in(k,k+"f"):
            if not os.path.exists(f"{B}/{w}"): os.makedirs(f"{B}/{w}"); shutil.copytree(f"{B}/src/{p}",f"{B}/{w}/repo",ignore=shutil.ignore_patterns("AGENTS.md","CLAUDE.md"))
        os.makedirs(f"{B}/{k}/logs",exist_ok=True); os.makedirs(f"{B}/{k}/scripts",exist_ok=True); os.makedirs(f"{B}/prompts",exist_ok=True)
        for n,x in(("work",WORK),("doc",DOC),("plain",PLAIN),("lint",LINT)): open(f"{B}/prompts/{k}.{n}.txt","w").write(f(x,k))
        open(f"{B}/prompts/{k}.fresh.txt","w").write(f(FRESH,k,f"{B}/{k}f"))
