# does attestation agree with known judgments? the 26 findings (the user: nearly all unclear; the three cleared: care floor, index probe, [verb]), the sample of 30, and human text
import pickle,glob,collections,json
C=collections.Counter(); n=c=0
for f in glob.glob("se/*.pkl"): a,b,k=pickle.load(open(f,"rb")); n+=a; c+=b; C.update(k)
pickle.dump((n,c,dict(C)),open("se/all.pkl.tmp","wb")); print(len(glob.glob("se/*.pkl")),"sites",n,"posts",c//10**6,"M characters")
T26="terminal verdict|endpoint surface|terminal-notify guard|authoritative gate|tool surface|audit harness|breakpoint tier|wire contract|invocation envelope|web tier|free-tier ceiling|review surface|cache tier|loaded surface|claim ledger|index probe|seam|fold surface|care floor|evening-review contract|safety envelope|web contract|bridge receipt|no-row-identifiers-leaked invariant|offline harness|strict gate".split("|")
T30="weapon surface|operator surface|recipe surface|black surface|key surface|capture machinery|per-tag machinery|verification story|two-thousand-year story|refund path|production path|capture path|rollback path|generation path|advisory path|hidden layer|callback layer|fold layer|roll flow|local-verification flow|welcome flow|tool loop|per-frame loop|crash loop|gate side|tenant side|single-file half|import boundary".split("|")
g=lambda t:C.get(tuple(t.rsplit(" ",1)),0) if " " in t else -1
print("26:",", ".join(f"{t} {g(t)}" for t in T26)); print("30:",", ".join(f"{t} {g(t)}" for t in T30))
print("known:",", ".join(f"{t} {g(t)}" for t in "attack surface|control plane|happy path|service layer|event loop|crash loop|quality gate|feature gate|api contract|smart contract|test harness|free tier|call path|code path|hot path|render path|request path|login flow|retry budget|error budget|trust boundary|module boundary|client side|request flow|data contract|read path|write path|credit gate|minutes ledger|api surface|security posture|audit trail|general ledger".split("|")))
