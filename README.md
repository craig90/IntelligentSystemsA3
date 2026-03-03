Run program like:

./a3 < board_name

There is a bash script called a3 that will execute 2PW.py


A few notes on ambiguity for certain move implementations:

I took the beeswarm instrucitons literally and set the program up to not allow
an opponent to move into the beeswarm area.  The prof said this is okay because that's
what he wrote, even thought it wasn't his intention.  

I do however allow a gorilla to push a piece into the swarm area as long as the gorilla
itself is not moving into the swarmed area.

I assumed that since a catapult cannot fling a piece onto a king, it can also not fling onto
a king with a jetpack

If two serpents are adjacent, they poison eachother and are removed.
If two grand empresses are adjeacent, they posion eachother and are removed.
If a serpent is adjacent to an opponent grand empress, they are both poisoned and removed.