d=${1%/}; o=sent4/$(echo ${d#text?/} | tr / _); ../target/release/satz query --json --path $d/ '(file :path ?p @p (sentence :prose ?t @t :node ?i @i))' > $o.s.json 2>$o.err
