All right. Good morning everyone. So this week we're going to keep talking about for the software engineering software Design and modelling part two.
0:02
And before we start, just a bit of reminder to you, uh, for any break and uh, week six and week seven.
0:12
So for, uh, um, during the week five, after your presentation, there is a, um, there are two post activities.
0:24
The first one is about the draw the initial class diagram for the student enrolment system.
0:34
This is quite crucial for your assessment. This is pretty much the, uh, uh, reference for your own project as well as the user case.
0:39
Uh, user case scenario. All week six there is one pre activity about initial class diagram.
0:50
So there are three tasks that you should do during the May break.
1:01
And before your um. Before your week stakes application.
1:05
Once you get time, once you finish those three tasks, make sure post this, um, your student workspace,
1:13
uh, on the Google Drive, and you should already create this for you and paste your work over here.
1:21
So during the class you were to can actually go through your, uh, back.
1:30
Uh, sorry. Task one give you give everyone's feedback for the how you class.
1:37
And feel free to make any notes over here, because this will be your main reference for your design phase, which is going to be your assessment to.
1:42
And going through this for, um during the week six u uh uh, bout to do the sprint planning for the how assessment three.
1:53
Assessment three is released.
2:05
So going through the assessment three there a um a reminder for you on week seven, we will start marking your assessment.
2:08
Three the first task, uh, which is a spring kicked off and go through the assessment three over here you will say, what do you need to do?
2:17
Um, the first sprint, add to the marking rubric.
2:29
How about go through your, um. Uh, your assessment three.
2:33
And go through the assessment carefully for this.
2:39
All right. Now let's move on to the, uh, lecture this week.
2:44
Right. So. So the.
2:52
Um. Um. Mouse refers to this books, uh, that you, um, that will help you to understand more of the software designing.
2:56
And of course, specific sequence diagram notations refer to the week five additional rating
3:05
and for the company and cohesion that is related to programming knowledge.
3:12
Uh refer to the week five additional readings as well to understand um to get a deeper understanding of what is coupling and what is cohesion.
3:17
But let's start looking at the first, um, part of today, which is following by the last week.
3:27
Last week we looked at the user case. What its user case, what its user case diagram.
3:35
And down the user case diagram.
3:41
Inside the dynamic diagram there is this diagram.
3:45
It's called a sequence diagram. Sequence diagrams are all about interactions.
3:49
It's inside the dynamic diagram, but they're more specifically about the order of each of the components and the how they interact with each other.
3:55
So now we're looking at how objects collapse over time to complete a task that think of them as a visual script of a system behaviour,
4:06
who sees what to call. And then one step dynamic diagram, also called behaviour diagram.
4:16
We use those type of the diagram. For example the use case diagram and their description is called use of case scenario.
4:25
And alongside was a sequence diagram to help us to understand the interactions.
4:31
Those type of diagrams are specifically useful during the requirements classification and system design stage.
4:37
They will help us for both developers and other stakeholders, to walk through workflows and require that use the case logic.
4:45
There are some types of events diagram, but the key is is that they align closely wasthe use case excessively.
4:55
While we need to validate the logic, um, validate the logic, or even there is some of the behaviours of a particular scenario.
5:04
Inmate benefits. Um is about model logic and its spike use using the static diagram or specific behaviour diagram.
5:13
We can highlight the gaps in the interaction and then prepare for the next stage, which is the actual implementation,
5:23
especially in some of the complex system where the order of operations really matters.
5:30
And the next stage is to refine them and you will use them for your attention.
5:36
So for the sequence diagram, uh, we need to highlight the importance of the notations as the symbols and notations describe the image.
5:45
Describe this type of the diagram. The sequence diagram will be used in different scenarios.
5:57
Uh we'll see some examples they used in different system.
6:04
And by understanding those highlighted specific symbols and components that will help us to.
6:08
Starting. Prepare your project based your project based on your op designing.
6:16
The first one is called Object Scene. Uh, we generally use the rectangle box to represent the symbol, and then inside those we define their type.
6:23
And their object. But this bowling ball format.
6:41
S1 means their type or their class. This one means their object.
6:47
The second one is about activation bar.
6:53
Activation bar. We also call them execution specifications.
6:58
So in the box that we use on the object timeline or object lifetime, this represent the period that object is actively doing something.
7:02
So it's time for sending, receiving or processing a specific message.
7:13
Or in 0.1 the object is being instantiated or terminated.
7:20
This one is called Actor Symbol. So it shows an external use or the system that initiates the interactions with your think with your system.
7:27
We know the user case diagram with a help with the user case diagram and the user case scenario.
7:41
We have already identified who is the main actors being interact with their specific.
7:47
User case. So those the actor will be the actor that we have already identified through the accused.
7:54
Okay. Cigarette? Now moving on to the next.
8:03
We all know we, um. We probably use package to help us organise the complexity of the system.
8:09
This is the package. Simple to include, to be, um, included.
8:17
One, there is a package. This is a live life.
8:22
Simple. Uh. It's online. This vertical line shows the passage, um, the passage of the time of each object.
8:26
So we'll place it under the object order symbol, and every message, event or activation sits along with this line.
8:35
X1 is called optional loop symbol. We normally used to.
8:47
We use this to model for loop if, loop if there or any conditional flows.
8:52
So for example, if a user enters invalid login credentials, a record message might be enclosed in this optional fragment.
8:59
The next one is called a similar. It looks quite similar with the loop, the optional loop symbol.
9:12
This one is called alternative tempo. This is used for decisions.
9:18
Think of it as an if else or switch case.
9:25
In modest, mutually exclusive path depending on their conditions.
9:29
We use the alternative frame with the label cards inside this.
9:35
Um, next we'll have three different types of message errors.
9:46
Those shows how objects actually interact across the different time.
9:51
The first one is called a synchronous message symbol.
10:01
This one, um, represents the sender waits for the receiver to finish before continue.
10:05
And if we use synchronous simple uh, message symbol, which generally there will be paired with the reply message symbol.
10:12
The reply message used to um, show the return values or the response after a synchronise uh call.
10:22
And if this whole. If this sorry.
10:32
If this code is not synchronised, and then we use a synchronised the message symbol to represent the standard.
10:38
Doesn't have to wait for the status for the reply message.
10:46
Those. Three slides includes the basic components for um, the sequence diagram.
10:53
Replace going through all the notations that provided by IBM.
11:02
Um. They are way more symbol and notation than those those highlight symbols.
11:06
Uh. Um, the main symbols or the notations that we will use store, uh, based on the opening sequence diagram.
11:14
Next two slides shows what a sequence diagram looks like.
11:26
Other notes. As I mentioned previously, sequence diagram can be widely used.
11:32
Uh, can be used in a variety of scenarios of, uh, different systems based on different language or even different tech.
11:39
As those, um, diagram only shows what, uh, uh, secret diagram looked like.
11:50
Your sequence diagram is a dynamic diagram that on the very bottom of the hierarchy of the,
11:58
um, the the diagram hierarchy, if you remember that we talked about last week.
12:06
The sequence diagram highly relies on all other artefacts that you have designed.
12:11
Take this as an example. Where this is the actor that we identify.
12:19
Hartford, who is the actor that has already been identified on the previous designers stage?
12:27
This is their object, the symbolic generalisation.
12:36
If we take this as an example, this is there the object state instantiate and this is the class that represent this.
12:40
Object that's been instantiate business class. The class type of this object.
12:51
This part is a timeline to represent the specific either object or their active.
12:59
This is the activation bar to represent one, this one, this specific to objects being extended for ten minutes.
13:10
All right. So for the sequence diagram. Other designing stage.
13:29
Firstly, how do we create our initial sequence segment on the design and.
13:35
Stage on the designing stage. Right now the artefacts that we gathered.
13:40
Uh, or we have what they call at this stage.
13:46
Uh, initial class diagram. You use a taser grab as you use a case scenario on the initial class diagram.
13:50
On designing stage, we should be able to identify the actors.
13:58
Who are the actors? Who is the actor being inject into this recipe sequence diagram.
14:03
Who are the objects and their lifeline and their message.
14:12
Those four components that design and stage that we should identify and we should be able to analyse them and for the next stage.
14:16
So, um, and a week six a by session ish, uh, we will have the opportunity to practice based on the current initial class diagram,
14:29
music diagram and use of course our how can we use utilise those to design your sequence diagram.
14:39
And current stage. We are still doing forward designing, which means before implementation,
14:56
we're start designing all the different artefacts and guide us through to implementation.
15:03
How to do the implementation. Up next stage.
15:11
Once on the income test and once um, enter into implementation stage after week seven.
15:16
Now is a time or need to refine the sequence diagram and uh, or starting during the parallel design.
15:23
Uh, last week we'll talk about what is forward designing backward design in parallel designing from an implementation stage.
15:30
Once we started, we started using our initial class diagrams, using all the artefacts that we gathered from a test and a second and third stage.
15:38
While studying refine studying to refine the sequence diagram by refining sequence diagram
15:49
that will help us to understand more of different components interact within your system.
15:56
And at that time, we should start working on the actual detailed or the actual sequence diagram that should include or view method.
16:04
Of course, there's a possibility of that and all of that behaviour, including whether there is a loop or a tolerance for.
16:14
Better methods being reported.
16:24
Okay, so before moving on to the next part, do we have any questions or would like to replace it or the sequence diagram?
16:29
I have no more questions. Moving down to the next part.
17:14
This time. This time.
17:19
Is there any more examples for us to refer to under addition already by going through this last week at this point of all that you have out that we.
17:24
I would go through. Enjoy. Married cyclist. Um, what, uh, what's the purpose of that?
17:36
And polish of their notations. So, uh, as we mentioned, as I mentioned before, you are now that a squad is unified model and language, it's.
17:40
What's that separate, uh, excuse language, but different steps for different object.
17:53
So you feel free to go through the, uh, the notebook.
18:00
Why that or any tweaks were provided for the late, uh, any of the examples?
18:04
Those, uh, not for specific. Up for it, not for specific examples or the probably not specific for your project by going through the textbooks and,
18:10
uh, the additional readings that will help you to understand, um,
18:24
the, the diagram and, um, applied session, you will have the opportunity to practice the knowledge practice,
18:29
um, those that you learned, um, specific apply to you or to your project that.
18:40
So any more other questions? Uh, it's quite obvious so far.
18:55
Less. We're going down to the next part. Software architect.
19:11
Sorry. Sorry if I speak quite low or if you can hear me clearly.
19:15
It's very flattering. I, uh, I'll google. It's because last week I've got a couple that, um.
19:32
Um, uh, um, so this is how it sounds like right now.
19:37
Sorry for that, but if you could really hear me clearly, please let me know outside.
19:42
Um. It's moving down to the next part.
19:46
Um. Software architect. Architect.
19:52
Architect. Architecture is essentially a high level module of the system, which helps us to see the bigger picture of the system.
19:58
The software. Architects. Um. Architects focus on a particular aspect of the system.
20:08
It's about their performance, their security, your cell ability.
20:14
But not just the code details. It is designed to be understandable to a range of stakeholders.
20:18
We emphasised. Who knows? Um.
20:26
Previous lectures. Stakeholders are not just developers of us, but we also have architects.
20:31
We also have managers. We also have ons. We also have customers that all consider us stakeholders.
20:38
Architectures. We can validate the properties of the system before we start building.
20:47
This will help us to avoid costly mistakes later on.
20:53
Um, help us to avoid any of, um, that mistakes in the later stage.
20:57
But most importantly, um, it serves as a blueprint, something that we can follow and reason about.
21:03
It is not about, well, construct the actual system.
21:11
You can think of architecture as a type of a building.
21:16
It helps us to shape how the entire system is structured, maintained, and eventually evolved.
21:19
And this is exactly what we're doing at this site. The design stage.
21:27
A software architect.
21:36
Um, so by going through what a software architect will probably help us to understand what software architecture Salford software architects.
21:38
Um. There.
21:50
The the rose includes the designing the system architecture, choosing the different components, their interactions and departments and software.
21:52
Software architecture. Uh, architect. They document the decisions and the rationale so the rest of the team can follow up.
22:03
They assess technical waste and non-functional requirements like security, scalability or performance.
22:13
They recover legacy system when things go wrong, refactoring or rebuild broken architectures,
22:21
and they maintain the architecture vision throughout the lifecycle.
22:29
Ensure the system invokes responsibility responsibly.
22:33
Um, they are not just ascended about to backpack a bridge.
22:38
That business makes the technical decisions and a few should provide the system.
22:42
Um, here's the link of the few tree deaths. Help me to understand, uh, this system architect.
22:48
Software architect, uh, talks about, uh, what makes a good architect.
22:55
On your assessment to the highlight two parts, you have the opportunity to experience what a software architect like,
23:04
especially for the designing and up documentation.
23:11
Right now we know what a software architecture or what a software architecture.
23:17
What does the software architecture? Now let's explore some of the UX, um, software architecture patterns.
23:23
Architectural part and help us to share proven solutions to recurring designing problem.
23:35
Think of them as reusable templates. Each order captures what kind of structure it defines.
23:42
One it is useful and one is not useful.
23:50
Those aren't how level parties like Stack or Singleton.
23:54
They operate at the system level. We usually describe them racially, with diagrams and table, summarising pros, cons and um, and their abilities.
23:58
So rather than, um, think about the wells, we apply the specific products that are already known to work in a specific context,
24:12
whether it's building modular apps or client server system or microservices.
24:23
Here are a snapshot of some common areas of.
24:31
Uh, of some common, uh, architecture parties you probably can come to in real world of the system.
24:35
Uh, I've talked about some of the parties that you might encounter in your study across different units.
24:43
The first one, the mode of is called, um, sort of PC mode or stand for boundary control and and similar.
24:52
This model usually used in early object modelling.
25:00
It will help us to define the UI logic and data representation in a clear way.
25:04
MVC model stands for, uh, Modal View Controller.
25:11
That is a classic web part. It separates the business logic from the UI and the user interactions.
25:16
The next one is MVP. Um, it's um involved evaluation of MVC, MVP and stand for multi-view reading model.
25:23
It is popular used in mobile and desktop application development like Android or tablet.
25:35
Klein said. The moto. This is the classic two tier architecture.
25:42
Um. This. Uh, there's not quite a clear separation between client interface and the backend in Benjamin motor system.
25:47
React to events like UI, eclipse message, the object call sync, or a reactive application.
25:59
Uh, early stage. Around this stage for Bailey Circus are the very first model.
26:10
The BC motto, highly used in the earliest stage of the designing of the system.
26:16
International football club system. Uh, in o p.
26:22
A PC Moto is um, is is quite useful.
26:32
It's a quite useful way to break down the responsibility of object oriented system.
26:37
This model helped us to structure our class diagram based on the rows rather than just the nails.
26:44
So the BCE. Each of the part, the boundary class, act as an interface between our system and the outside world.
26:51
Typically our UI, API controllers or any of the external system.
27:01
The fancy cloths and sit cloths represent up to man logic or business course things like the persistent or are central to your to out problems.
27:08
Vice like customer what products that were practice those last the initial class I based on the dictionary of obstructions most of us we
27:20
identify they orange eventually become xy cloth and that in between of those class we can consider and there's our class as a state,
27:31
as a bridge or control class. Handle the logic and coordination of user actions.
27:45
You can think of that like a fake class and manage the flow of information and a logic or trend.
27:52
Boundaries and entities. So why do we even use the.
27:59
Potter a key benefits of the BC palette as organising classes by rote are just function, or that instead of looping everything into one big class,
28:08
we clearly separate the classes that deal with interface, which is done re assess flow,
28:20
which is a control and their business logic or data, which is main, which is their attitude.
28:26
This help was one of the major principles that we thought we should follow for the next stage.
28:33
It's called a separation of concerns. How you ought to deal with business logic and logic just doesn't care about UI.
28:39
Rendering the separation makes our code easier to understand because we know way to look for different responsibilities.
28:48
It is also easier to test. We can test the control logic independently from the UI or their specific database related with that entity,
28:58
and eventually it's post them and tests while a requirement changes.
29:09
We only need to talk to one layer. That being said, Edmodo is the foundation for the scalable the ten software,
29:14
and we'll see the same ideas in more advanced products like MVC and VM or cloud architecture.
29:23
And that is the reason why we start from the VC model.
29:33
There are some benefits and benefits that you see and provide.
29:39
The first is, though, two of the responsibilities each of class has a one claim road, boundary control or entity.
29:44
Let's reduce the confusion about what a class should be doing and how parts to avoid.
29:53
Loaded. Got class. Starting from week seven, we will keep exploring different design or plantation issues.
29:57
One issue that we want to avoid is make your major outpost as a class.
30:06
Ability that we can isolate over time based on BC Potter, and help us to isolate logic and test UI independently of the UI or state or the database.
30:14
For example, we don't have made the UI to run a unit test.
30:26
Our multi logic.
30:30
Uh BC also provide us the reduced ability to add to the classes, often content business verse that are applicable across the multiple use cases.
30:34
Because they're separate from the controlled FBI.
30:46
They can be reduced slightly. Uh, for B.C. motor also helps, uh, to improve team collaboration.
30:49
A team can work in a parallel front and, um, you know, parallel way.
31:01
And this enables smoother team based development and fewer merge conflicts.
31:07
BC. Also, um prompts for notes in copper design.
31:14
We're talking about decompensation corporate education later on.
31:18
This will make our system easier to extend to inspect or swap out components, for example, replacing a UI without touching our core logic.
31:24
So that's going to be obviously our type.
31:36
An entity clause stores long lived data and a represent the core business rules or concepts.
31:41
These are often the classes that map to tables in a database, but more importantly, they occur in a minute of the business logic.
31:49
And so once we're starting, identify or gather the entities from the dictionaries.
32:04
Those are typically nouns in our requirements. For example, use as product orders for entity class are not.
32:10
Sometimes they're not. Yes, but they're typically nouns from our guests or the dictionary.
32:19
Um. The anti class persists across time.
32:28
For example, on user objects, um lives on a system even if that user is not logged in.
32:32
They should be designed to capture and storage that I cross.
32:39
Multiple use case. Well use the store type entity to represent the entity class.
32:43
Last week, if you remember what we talked about class diagram there are different type of the store type, including enum abstractions.
32:53
We apply the entity inside the store type to represent.
33:01
The Entity Clause. So while we we've read through the requirements, if you spot nouns, the caravan and data that early one specific interactions,
33:06
we're likely looking at that and t-cross most closely identified on the first draft by the dictionary.
33:19
They all actually classes. Next part is the boundary class.
33:26
The boundary class represent the interface between the system.
33:31
And the external world. This includes anything that connects the system to the user, to the devices or other systems.
33:36
We can think of the broader class as a service layer that handles inputs and outputs in practical um.
33:46
It could be a UI screen, a web, or even a sensor handle the effects of the AI or system.
33:55
For example, um, the UI or the boundary class should be located form booking page UI sensory input handler.
34:04
Those classes scattered user input, display output and pass data into the control layer.
34:13
They don't make the session themselves similar to the edge class and use a boundary.
34:19
Put the boundary inside the stereotype to represent this type of class.
34:25
Take, um, a real world example. If we think of the system like a restaurant,
34:32
a boundary classes will be issued as or the weights that they interact with cosmos that they don't cook or manage or they don't cook, um, at all.
34:38
The only delete the subtree and they don't even manage the inventory.
34:50
They just passed information between the customer and a kitchen.
34:55
All right. Next question. Not not next next slides.
35:04
The final part is our control clause. So what is control clause a control clause.
35:07
Manage the flow of the data between the boundary and add two layers.
35:14
It coordinates the logics and the decision maker that doesn't store any of the long term data.
35:20
Uh, it handles the behaviours and rules of the system.
35:31
For example, what happens when user clicks hook?
35:34
Now the logic slaves in the control class, for example, e-payment processes that,
35:37
uh, will keep all those login managers of those to be, um, a controller.
35:44
This controls those controls, how the inputs are interpreted and direct interaction with the backend or our entity class.
35:51
Similar to the previous um so tightly put the control inside the stereotyped.
36:01
So we can't. We can thank the restaurant.
36:11
Um, it's a boundary class. All the way stops and the entity classes are the kitchen inventory.
36:14
Then the control classes are the restaurant managers coordinating orders, making decisions and keep things flowing.
36:22
All right. So before moving on to the detail class diagram, do I have any questions for the um.
36:33
System architect part is at about the BC model.
36:41
There's a question hasn't asked in a session or question.
36:50
I don't see any questions here. Yeah.
36:55
Can you speak to the. Okay. It was about the late summation penalty.
37:06
Uh, what about, like, the summation patent? Do I get a penalty if I were to submit a few minutes late?
37:44
Uh, regarding all the administrative, uh, questions, please email the brown cow.
37:50
Um, now I will, um, you will be able to help.
37:55
But in general, um. You can refer to the Monash led penalty.
38:01
Uh. Uh, late penalty.
38:05
Uh, well, how how the old university apply for the late penalty.
38:09
Let's move out. If no more questions. Let's move on to the next part.
38:19
The last segment. Last week we looked at the initial class diagram.
38:22
Um, um, um, the initial course, I think our main goals, uh,
38:28
main goal is to create the Dictionary of Abstractions and extracted most of the empty classes to help us understand the system better.
38:33
Before we moving down to the detailed class diagram. Let's dig into the OP design, especially how to complete our detailed class hyper.
38:44
Take the initial class diagram. Usually dropped views during the analysis stage and turn it into a designer level artefacts that developers can use.
38:54
This means designing the products in terms of the classes identified, where the find them by determined attribute formats and the data types.
39:05
Think about what type of data each attribute has and this will increase precision on the proposed and monitoring temptation.
39:18
And they're assigning the method. Every class should reflect its responsibilities.
39:28
Sake. We need to ask ourselves, what does this cost?
39:33
Nature to assign in the method that fulfilled those responsibilities.
39:37
The stage where a design analysis become old.
39:42
Designing what? Moving from what the system must do to the next state.
39:46
How the system would do it. Examples for the sorry for the attributes parts.
39:51
So how to add the attribute or access modifiers for their notation?
39:59
Specific annotations were okay about this uh, last week.
40:06
Yeah. Let's talk about from oh designing uh from uh uh uh.
40:10
Design designing perspective. How do I identify the attributes?
40:17
Again the attributes specify order type. Take the dates format as an example.
40:22
The different regions use different formats. As they use mouse they add the idea.
40:29
Europe or Australia we use a day, month or year.
40:36
We call this a different format.
40:42
Space requires ten characters, so space matters if you use is showing that if we use screen it's probably not good yet.
40:43
We could consider that data type in the programming language, which avoids ambiguity and allows validations.
40:54
So always think about the type of storage format and whether an added data type would be more reliable than using a plain text.
41:02
And the method. Now lets talk talk about assigning method to our class, the operations or behaviours that they are responsible for.
41:17
We can throw out two questions to ask the use question to ask ourself.
41:28
How to find the operations. We can start looking at the responsibilities.
41:34
Those are documented in all requirements and analysis artefacts like the use case scenarios that use assurance.
41:43
And our, um, use of case diagrams in a sequence diagram, except as for trees.
41:51
And also look at our interaction diagram. What sample?
41:59
The sequence type. Those shows how the object clapped over time and are shaped.
42:03
Uh, who is doing what? For example, who initiates what operations?
42:08
So we don't we don't really invent method out of the air.
42:15
We trace them logically from our early artefacts.
42:20
The next question we need to ask ourselves is how to decide which method to associate with which class.
42:27
Solid method to the class that has the data it needs to operate up.
42:35
This is the essence of information hiding. Only expose what is necessary at key plantation in details private.
42:40
This leads to a high cohesion with a class at a low coupling between classes.
42:51
So if there's one mind to something that's probably reminds you one to suppose of old people.
42:57
In population. Take this o or use this example to talk about to to understand what is informational highly and related to to all designing.
43:05
What is encapsulation? So just say we won't just send flowers to our to your ads in New Zealand.
43:21
We can just call the why hundred flowers and ice our order.
43:29
But do we know where the why how the virus is located?
43:33
We don't only know the number, so we know which florist in New Zealand will actually deliver the flowers.
43:38
We probably don't either. But what matter is what the system does and not how it does it.
43:46
We want that. But eventually the final benefit as a flower is being delivered to our ad and that to our end.
43:53
That's it. Right? So the principle, is it out?
44:02
I did the internal implementation details from the caller or users and allow us to change or improve internal working,
44:06
of course, without affecting other parts of the system.
44:16
In practice, this means keep the attribute private, exposing only a public interface,
44:20
assigning responsibilities to classes based on the data ownership.
44:30
And this is all about export access. Modify.
44:35
Obsessed. Obsessed. Modify. Accessed. Modify us.
44:41
It's a bit of a recap of your previous open knowledge.
44:46
Public means everyone can accept it. Uh, access it.
44:49
Um, um. That's there. Take me as an example. You get it?
44:54
Again, I would be public by that means the other the cloud itself can access it.
44:57
Uh, the content part of the matter is going to be their setup.
45:05
Um, the protected means accessible within the class and its own subclasses.
45:10
The general useful one would design class hierarchy and want the child classes to use or extend functionality.
45:16
So the access modifier would need to apply to those attribute and method.
45:25
Some of the language, especially the language that we use in opaque Java, it's enforce the language,
45:29
uh, enforce the specified uh method or the attribute have access modifier.
45:36
In Python, those are mostly B conventions, but still important for a good design can be especially applied for all people.
45:43
Uh, OP, do you use uh accessed modifier to control the visibilities and protect internal logic to adhere the information hiding principles?
45:51
This is core to maintain ability to security and modularity.
46:02
We'll need to assign the method to class.
46:11
And this is where we apply that responsibility driven design.
46:14
Uh, mutator and accessor to each of the clos.
46:19
The mutator is the sudden. It should be private together.
46:24
First accessor which should be public. Assign the responsibility.
46:29
We assign the master to the object that has the data or responsibility to the object that wants that data.
46:35
So yeah, think about who owns that specific behaviour.
46:43
And the responsibility. Dreaming. Deciding. We can take this as an example.
46:50
Clyde says, send a message to the object O. And who is responsible for handling the request?
46:55
A C doesn't or cat really know how it happens.
47:02
This is about encapsulation. Or that information society.
47:05
And once I finish the task that we test the control to see.
47:12
So the key idea is don't put the logic in the wrong place with where the data lives and where the responsibility lost this to by following this,
47:20
that will ensure to create self understandable code and reusability and low coupling.
47:31
Data, of course. I grew up as a. What?
47:42
A detailed class diagram. What? Make it as a detail we finalise.
47:45
In conclusion, we finalise all the attribute types.
47:51
Other strings. Date. Other. Integer. Lesson method by style.
47:55
The interact interaction diagram like a sequence diagram based on your prototype.
48:01
That way you can create. We create on the first stage and our SRS at Dictionary of Abstractions.
48:07
Um, we rely on our functional requirements now, functional requirements, etc. etc. and next step um, now step.
48:14
We also need to define the our types of each class.
48:24
Uh, our project, the BCA is the most suitable, uh, model for our project.
48:28
We applied boundary control and NC uh models to actual detail class and or create the entire.
48:36
We need to keep the asset classes as simple as possible.
48:47
We don't want to overload them with logic and for overloading the entity class,
48:51
that will leading some design issues that we'll talk about in the next section.
48:57
And with only one reason to change the class solid principle.
49:03
Sorry for the solid principle. Uh, or we'll all talk about the solid [INAUDIBLE] pot, which is, uh,
49:13
one reason to change for class is to follow up the single responsibility principles.
49:19
So following this, there's a set notation for what should be included in each of the detail class diagram.
49:27
So before moving on to a have questions or anything I want to revisit.
49:49
I'm going through again on the previous section. So.
49:54
We leave out the getters and setters in our class diagram, um, under which um stage.
50:01
Stay height weeks. What stage?
50:46
I were assigned to the seller's errors.
50:49
Eventually for the eventually on the data on the initial cluster.
50:55
I grew up in the stage. At this stage, uh, our main focus is to extract the of the, um, the entity or the business logic from our requirements.
51:01
And so just, uh, to help us to understand the system better.
51:12
So at this stage, the method, no matter gather or seven or any of this, the method is not required or we couldn't really figure out at earlier stage.
51:17
But by going through the, uh, design it again.
51:29
Again, uh, on the previous sections we're talk about how do I identify method and how do I assign a method,
51:32
and eventually would need to assign all the method to the classes.
51:39
Yeah. Uh, and after, um.
51:55
After I identify, uh, attributes and the classes first, then following the,
51:58
the the, uh, the steps I, we talk about, we need to identify the access modifier.
52:07
We need to identify each of the method. So select answer yes or the method should be identified.
52:15
So I hope that helps. Um. Thanks, John.
52:33
And the other two that involved doing this.
52:37
Um, you ask questions.
52:41
Uh, hopefully that will help you to understand what should be included in policy in different stages before moving down to the very last part.
52:43
Let's take a quick five minutes break. And if you have any questions, feel free to, uh, pop into the sections or chat with each other.
52:55
Chat box. All right, let's moving down to the final section of this slide.
53:05
It's about designing infrastructure engineering. Um, so software architects actually do one day face design issues, which happens all the time.
56:29
But design issues echoes to the subproblems in large scale software architect.
56:52
We rarely solve a single big designing problem is that we break it down into smaller subproblems.
56:58
This might be things like choosing a communication or course, designing our authentications, or deciding how to structure our database access layers.
57:07
Decision making process inside of the decision making process.
57:19
Each of the subproblems has multiple design options.
57:25
For example, alternative solutions. The architect must evaluate each options and make a decision.
57:29
Designing decision. Selecting the best fit solutions.
57:37
This process of navigating the decision space is what defines the architecture thinking.
57:42
So on a diagram. This problem space is divided into issue one and issue two.
57:49
For each of the issues we explored the designing alternatives.
57:55
And then a final goal is to reach a drawing decision box the optimal solutions.
57:59
Okay. All the main issues will look through, um, for our design and this by looking through the design for different components for the class diagram,
58:06
even for your sequence diagrams, that will help you to reduce the complexity of the system and to present some designing for this, uh, prevents some.
58:17
Bat cult experience and to lead into it, that design, it's hard to lead into a bat project.
58:31
They are generally, uh, those that uh, different designing aspires or decisions for.
58:40
Look at us keep it simple, which is called kiss the compensations and will also back only through their competent level,
58:46
location level, and whether they have a circular dependencies to help us to refine our design, to guide us to a better interpretation.
58:56
First, we'll talk about a first. Um. Uh, design in principle.
59:08
You know, kiss doesn't mean lazy or minimal.
59:14
It means, um, intentionally simplicity.
59:17
The goal is to design a system that are easy to understand, easy to maintain, and easy to scale.
59:22
But this is important to simplicity. Takes that effort.
59:28
It's not automatic. We need hard work and experience differently to simplify a messy reality into something clean.
59:33
Uh, we see on the left side here, we see, um, a tangled mess up the boxes and errors.
59:44
This means there's no claim model, no separation of concerns, and probably tight coupling and four obstructions.
59:52
This connected one reflects what happens. One design in a skipped ad code.
1:00:01
Just growing and not about. On the bright side, the same or function analogy is more acute with a claim with a proposed for connections.
1:00:06
Each class has a claim by each class by a single row,
1:00:19
and follows the single responsibility principle, which is the first ask for the solid principles.
1:00:24
This structure makes it easier to test. Make it easier to refactor and hand over to future developers.
1:00:33
The next design principle is about decompensation.
1:00:43
So what is decompensation? Decomposition means breaking our system down into dependent smaller parts, often called a subsystem or modules.
1:00:47
This is essentially where our system got too large to manage as a single unit.
1:00:59
Why do we need to decompose? Smaller components are easier to understand.
1:01:06
Instead of the one giant. The job instead of the one John Chunk will have to.
1:01:13
You'll have to focus. Manafort will have focussed on Manafort much of.
1:01:21
And by decomposition it's easier to change or replace parts if one module changes.
1:01:27
For example, with this bias stock, others don't necessarily break.
1:01:34
And by decompensation. It's easier for us to support the team collaboration, multiple deaths or test.
1:01:40
Our teams can work in parallel without stabbing.
1:01:48
Oh. On this diagram.
1:01:52
For example, the VK is analogue sprayed in brakes.
1:01:55
Uh carb. Sorry.
1:01:59
This diagram shows the V code as a card system under here each car is composed by the body.
1:02:02
They're electronics and that power trains.
1:02:10
And each of this can be read. Designing or designed can be tested and McKenna independently.
1:02:15
Otherwise set aside the diagram. Uh, on this, uh, we, um, this is how we can decompensated a soft subway.
1:02:23
A typical software system decomposed into, for example,
1:02:33
invention management system as their main system and their inventory search the stock module and the supplier and distributor stock budget.
1:02:38
We can replace any of the major, for example, the sliced stock model with the modifying and the of the test.
1:02:50
So a key idea for our projects to think in markets that we talk about, a BCC module will help us to decompose that system.
1:02:59
Uh, it's decompose your design. We use the decompensation, we try to come and post the system to assign a team responsibilities.
1:03:12
So we choose that dependency. Um, dependency that I've made to reduce the dependencies.
1:03:24
Um, uh, tangled with each other as we showed, um, previous slides.
1:03:32
And it will help us to build a scalable system.
1:03:38
The user story is also a good tool to help us to decompose the system into a small part.
1:03:44
And later on by having a good artefact, by having decomposed system artefacts will help us to collect by using the kit,
1:03:52
but it hardly any of the gate up and down will be easier for us to manage the bridge to manage the merge request.
1:04:01
Uh, next true part is about coupling and cohesion.
1:04:11
Coupling is a measure of. Interdependency between modules and components.
1:04:17
It tells us how tightly connected different parts of our system are.
1:04:24
Second plane of, um. There's Taiwan.
1:04:32
I coupling of this diagram here it shows.
1:04:38
Each of the modules are overly dependent on each other.
1:04:42
If we compare to this. And the any of the changes in one major.
1:04:48
Might break or break into others.
1:04:58
And if the diagram shows in this way, eventually starting from station, that will make testing, debugging and reusability much harder.
1:05:02
This shows in node coupling that when aiming to update the model, it has minimal advances.
1:05:12
Each module can function more independently.
1:05:20
They are easy to test, modify, and scale. Use low coupling as a rule of thumb in our design decision.
1:05:24
We can try to use a question to ask us and this module be change without affecting others.
1:05:34
For example, if this being changed, does this affect this module being affect if this design if this one module being changed?
1:05:42
This module is definitely affect which one to also ask.
1:05:51
Our questions can be used in this module.
1:05:55
In other project. If we try to move this module out from our system.
1:05:59
This will have a minimal impact.
1:06:08
Maybe only this won't just be impact, but if we try to move this module out based out, this design of the module would be.
1:06:10
So. So low coupling often goes hand-in-hand with cycloaddition.
1:06:21
Which we'll talk about next. Um, your last week's, uh, bisection practice.
1:06:28
We have our first draft of initial class diagram of your student enrolment system.
1:06:33
We mainly last week, we mainly focus on the dictionaries of abstractions and about their energy costs and their basic relationships.
1:06:39
Now, if we can refer back to your week for a place I should practice identify, is there any sign copy issued already exist in your.
1:06:51
Practice in the student enrolment system.
1:07:04
If at this stage we haven't assigned the method into them, we haven't assigned the data type access modifier into them.
1:07:08
If they are already complete, issues exist.
1:07:16
It's better to try to resolve at the earliest stage rather than later stage as a later stage.
1:07:21
After we assign all the method and after we started patient.
1:07:27
What? Well, there were definitely more and more relationships shows up and eventually it might lead to a very high coupling.
1:07:33
And, um, not designing. All right.
1:07:42
Next. They are siblings. Coupling and cohesion.
1:07:46
All this talk about copy and paste tradition means how closely related the rest of the single module are.
1:07:51
Think of it as how bouquets uh uh or a how focussed each class or the component is.
1:08:01
This is a tricky issue that all the matter and data with one motor are working towards one common goal,
1:08:12
and the mojo does one thing well and the only thing.
1:08:22
It's easier to understand. Go off the market, post you on this message.
1:08:26
You understand it's easier to maintain and reduce. And the model does lots of unrelated things and they've done it.
1:08:33
Um. They don't have cool relationship with each other and it becomes harder to test, debug.
1:08:42
And a skill looks like a, uh. And.
1:08:51
If we try to find one thing, Tom. For example,
1:08:56
why don't you find once the second method operations by high to ensure it's easy to
1:09:00
find throughout the fact that what's easy to identify inside one what you like.
1:09:06
By going through this, it's hard to go. What class represent?
1:09:11
What? The first easy way to look through their cohesion is in P by following that single responsibility.
1:09:16
We try to achieve the um application by.
1:09:25
Fulfil the mission of each of the classes.
1:09:33
Let the class to perform their own responsibility.
1:09:37
A high complication class is like a specialist dedicated email sender.
1:09:42
The email sender perform all the email sender responsibilities.
1:09:48
But a low cohesion clause is like a confused intent.
1:09:54
I would like half, um, tax calculator, half decent tracker.
1:09:58
Soph. Um, to make her more or less just a lot of responsibilities, but does not perform a specific responsibility.
1:10:04
So, um, voiced the condition, a copy editor here.
1:10:14
So we're always trying to lower the coupling of the system, and we're always trying to, um, increase the total user waste in the module.
1:10:19
And here at this stage it's easier, or it's quite obvious to identify the coupling issues, as the coupling issues exist in between classes,
1:10:32
but not tradition issues at this stage where it's probably not that obvious to start out,
1:10:45
but look at the attribute identifier that state instead of the relationship in between class would help you to,
1:10:53
uh, draft or gave you an idea of what clinician level of your current class.
1:11:01
Once we start in temptation. Once we building up your method and attribute.
1:11:09
Once we have you code implementation base, it's way more easier useful to identify whether they are traditional agents for specific
1:11:14
different degree of cohesion and cooperates with to the week five additional waiting.
1:11:25
In the apply session. Not apply session. Sorry. In the lecture section.
1:11:31
The slides will provide you different levels of cohesion with a code example and different level of coupling with code example as well.
1:11:37
The next of final design issues we'll talk about at.
1:11:51
It's one of the most common based on issue. And this design issue is very easy to identify as cause.
1:11:55
Circular dependency. Circular dependency always generally often occurs while class A depends on class B,
1:12:03
and class B also depends on class A, either directly or indirectly.
1:12:12
And basically the flows dependency from looks like a look.
1:12:17
If, um, refer to your wakeful session practice on this channel.
1:12:26
This session. Um, if there is circular dependencies, it should be very easy to identify.
1:12:30
Why do we need to avoid circular dependency?
1:12:39
Because it breaks the principle of decompensation, which we just, uh, which by decomposition will help us to modularise a system.
1:12:43
And if this cycle of dependency exist, a hard for us to test independently, similar to the coupling issues.
1:12:56
If we want to test out this one specific market because of the dependency circle with each other, it is a.
1:13:06
There's no way to perform a single unit test in one module.
1:13:15
And it's also because of that I'm not.
1:13:19
Decomposed and it's difficult to maintain or extend that also.
1:13:24
Circular dependencies often lead to all the design issues that were talked about in previous sections.
1:13:29
Title colonies. And, um, about the prohibition issues.
1:13:37
The design. And, um, the rules here are, for example, the coal police must.
1:13:43
Alice must depend on colours, not the other way around.
1:13:52
Solid despite. If we relate the circular to circular dependency.
1:13:57
Why the object oriented programming?
1:14:06
So I suppose low level modules should not reach up to the chain to call higher level modules.
1:14:10
This is the solid. The D stand for dependency inversion.
1:14:19
So the quick fix of the cycle dependency is to introduce abstraction layers or interface.
1:14:26
Um. So for the last break, we'll talk about they are different types of Stuart.
1:14:38
There's also some other Stuart type or use abstractions.
1:14:44
It's inside the inheritance. Uh, in the inheritance we have.
1:14:48
Um, basic inheritance. And I, uh, highly abstract of the hard as obstruction layers, which is to obstruct us and the realisation it's another.
1:14:55
Relationship that we use to highly, uh, extract the layers.
1:15:11
We also fix through dependencies, but considering the interface.
1:15:16
That is your next stage. Implementation stage. Or your detailed class diagram.
1:15:20
All right. The very last part of the design issues, the old Pete,
1:15:28
tell us some of the old key principles help us to solve some of the current design issues that exist or is likely to happen.
1:15:33
One principles of this um, the OPI or the may the go to principles of OPI.
1:15:44
How posture solve some of the designing issues that could, uh arise.
1:15:51
It's a solid principles. Um, everyone from our units should already have, um, the old pin knowledge.
1:15:59
So we'll just do a quick recap of what is solid principles as a single responsibility principle.
1:16:07
A class should only have one and only one reason to change.
1:16:14
Um, this class. In practice, we don't overload class with unrelated functions.
1:16:20
The open class principle started this by follow up the single responsibilities that will help us to follow,
1:16:29
um, to provide a high commission within the module.
1:16:36
By following of open closed principles. Open close principle means wish.
1:16:42
Um, it's, uh uh, it should be about, uh, it should be easy to extend the behaviour without modify existing.
1:16:48
Hope so. Think about all the design and the earliest stage.
1:16:58
Identify this one way. It's core is a relationship by use in that it will help us to reduce the complexity and also help
1:17:02
us to identify a module that easy to extend the close modifier by going through by following up,
1:17:10
open, close, principaux or easy to help us identify any of the coupling issues.
1:17:19
Liskov substitution press post. Um. So this list of substitution principle in Java, it's very hard to break down.
1:17:27
Uh, we don't have to go into details of specific this.
1:17:37
Suppose. The interface. Segregation means, uh, fewer, smaller rows, specific interface over large.
1:17:41
We, uh, we prefer a smaller row specific interface of, uh, rather than a large general proposed ones by following up interface segregation.
1:17:51
That will help us to solve some of the, uh, decompensation, uh,
1:18:01
problem maps to help us to follow up the design decomposition, I suppose, and also to help us to keep it simple of case.
1:18:07
And also to help us to solve the circular dependencies.
1:18:19
The last part is dependency inversion principles. Dependency inversion principle.
1:18:24
Means um depends on the abstractions, not their concrete implementations, which is high level shift patterns.
1:18:28
Low level, low level shouldn't depends on the high level use interfaces or chart class to decomposed components.
1:18:36
Um by following up the dependency inversion principles for help us to solve the cycle of
1:18:46
dependencies that also help us to improve the creation and also help us to decompose the system.
1:18:52
Okay to summarise this work the finer parts of designing an architect.
1:19:04
The first part would talk about what a sequence diagram and how the importance or what the definition of each of the notation for sequence diagrams.
1:19:10
For your session, you will have time a chance to practice.
1:19:21
You have a scenario for each worker s group to practice the sequence diagram on a specific project, a specific set up scenario.
1:19:24
We're talking about some of the architect part, and also we talk about the main order bases that we use for our project.
1:19:35
As a beginner software engineer, we talk about fully armed by the by the help of the designing audience or architect partners.
1:19:46
So this will shape the class into a detailed class diagram and eventually guide us through the implementation.
1:19:57
And so going through some of the design issues that will be easier to support out in our different artefacts specific for
1:20:05
the detailed class diagram or sorry initial class diagram details class diagram and by following our P design principles.
1:20:15
All these principles eventually, on the implementation stage, will help us to refine design,
1:20:24
to simplify out implementations, to guide us through how to provide a better implementation structure.
1:20:29
Okay. That's, um, concludes everything for this week's.
