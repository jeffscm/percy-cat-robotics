# Percy Cat · iRobot project

Percy is an experimental AI cat companion by Jefferson Scomação. An iPhone displays the character, while a Python game loop decides how Percy reacts to voice, camera input and suggestions from a language model. The project explores MechDog and MiniHex as physical platforms.

![Concept rendering of Percy’s iPhone cat face on the MechDog platform](percy-concept.jpg)

*MechDog and iPhone concept rendering.*

## What happens when an AI suggestion arrives late?

Imagine Percy’s model suggests resting. Before the answer arrives, the player pauses the game. Applying that answer immediately would let the model change Percy’s behavior after the player stopped play. In Percy, the game loop checks the suggestion against current state when it arrives.

Run the standalone replay with Python 3.8 or newer:

```sh
python3 reactions.py
```

The replay accepts a current rest suggestion, then exercises five rejection cases: expiry, changed controls, pause, a delayed game tick and an unsupported action. Each line prints the decision and checks it against the expected outcome.

This small adaptation of Percy’s reaction logic uses synthetic proposals and a virtual clock. It runs offline without an iPhone, robot or model credentials. The full prototype also explores perception and physical movement. The replay tests software decisions only.

[Read Jefferson’s account of building the prototype](https://medium.com/@jeffscm78/exploring-ai-robotics-0c94aec34c69).
