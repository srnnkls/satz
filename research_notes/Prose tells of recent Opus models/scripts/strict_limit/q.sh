d=${1%/}; o=sent/$(echo ${d#text/} | tr / +); B=../target/release/satz; [ -s $o.n.json ] && exit 0
$B query --json --path $d/ '(file :path ?p @p (sentence :prose ?t @t :node ?i @i))' > $o.s.json 2>$o.err; $B query --json --path $d/ '(file :path ?p @p :prosewords ?n @n)' > $o.n.json 2>>$o.err
