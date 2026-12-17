# Developer Notes only
- [ ] Modelling elastomeric cost needs to be corrected. Currently $10,000,000 buys 200,000 masks. It's not clear enough that elastomerics have multiple parts. This should be made much more explicit in the model of it. (Could add more sliders for each bit?). It's either made as an assumption built in but transparent, or it's something people can change without being complicated. 
    - [ ] Can have base assumption that money goes towards facepiece first + one filter piece first.
    - [ ] Can have simple facepiece:filter ratio to determine the cost of the kit

- [ ] Explicit maths and modelling made clear somewhere. Could be tied in with later point of adding "$XX,XXX buys A,AAA mask A, BBB mask B and ..." 

- [ ] Add muted superscript letters for footnotes (distinguishable from references) 

- [ ] Need to make duration of stockpile in use more of a headline figure/result

- [ ] Needs to be clear how many exact days are provisioned for. Specifically, if weekends and off days are counted of it it's only 'working days' etc. How many days per month etc too. 

- [ ] Make clear how protection factors are modelled. Maybe raise the fit factor vs assigned protection factor aspect - maybe this is solved by allowing the user to change the given protection factors.

- [ ] Elastomeric symbol neeeds to be changed to something that looks more like a hefty plastic half-mask with chunky filter slots on the bottom. The two circles at the moment look like ear loops (We also need the filters on the elastomeric to look better - placed more diagonally as they are in real life, instead of side to side. The suit also looks odd.)

- [ ] 2 yr staying put kind of implies that that's the minimum amount a stockpile should reasonably last. Which is pretty misleading. It makes 6 months look like not enough time when it may well be. 

- [ ] Ideally we would have an advanced button somewhere to change some of the underlying costs and variables from their defaults. So people can input their own prices

- [ ] UX thought: An early thing that needs to be read is "$XX,XXX buys A,AAA mask A, BBB mask B and ..." so it's transparently clear what the budget is going towards. 

- [ ] We should allow for allocating to the nearest mask, not the nearest cent (budget bar currently snaps to 1% of the budget; a money step, not a thing you can buy) probably fixed by a 'smooth steps, steps per kit' tick box/toggle
    - [ ] When adding this we should add how much money is unspent as a detail somewhere.

- [ ] Maybe we add some spread to the protection factor plot? Or maybe we have points correlating to the size of the population if 75% have 60% protection and 25% have 90% protection we have two cirlces at those two points, with the size denoting how much of the population is represented. Hmm, this is tricky though with 'points' as it's a continuously plotted measure, so maybe bars? or other faded lines with differing thickness, and an average line shown? Don't want it to get too visually cluttered though. 

- [ ] Maintenance costs should be added as results somehow. "How much would it cost to maintain this stockpile?" This is the longevity information conveyed really. 

- [ ] Some monetary budgeting numbers: Maybe individuals provided for per \$, protection per \$

- [ ] "How many 'protected worker days' does this stockpile buy?" should be a clearly answered question

- [ ] Is it possible to add in some way of sharing the exact instance? Can the set values be put into the html link for people to share?

- [ ] There is an open question of how to handle pandemics hitting just as things are going out of date. Maybe this is solved by the longevity maintenance question.

- [-] (Rejected idea now) Old thought for a summary graph: plot of 2 outputs traced out as the user explores different mask distribution combinations.

- [ ] Update wording style in notes

# Other's Notes
