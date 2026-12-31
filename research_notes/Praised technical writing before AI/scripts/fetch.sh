IFS=$'\t' read -r n u p e <<<"$1"; S=$WORK/praise; g=$S/git/$n; [ -f $S/raw/$n.sha ] && exit 0
export GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0
[ -d $g ] || timeout 240 git clone -q --bare --filter=tree:0 --single-branch $u $g 2>/dev/null || { echo "$n clone failed"; rm -rf $g; exit 0; }
c=$(git -C $g rev-list -1 --before=2022-01-01 HEAD); [ -z "$c" ] && { echo "$n no commit before 2022"; exit 0; }
mkdir -p $S/raw/$n; if timeout 200 git -C $g archive $c "$p" 2>$S/raw/$n.err | tar x -C $S/raw/$n 2>/dev/null; then echo "$c $(git -C $g log -1 --format=%cs $c)" > $S/raw/$n.sha; echo "$n $(cat $S/raw/$n.sha | cut -c1-8,41-) files $(find $S/raw/$n -type f | wc -l)"; else echo "$n archive failed: $(head -c 200 $S/raw/$n.err)"; fi
