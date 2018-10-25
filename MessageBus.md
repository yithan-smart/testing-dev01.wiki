## Introduction

[MessageBus](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/message/MessageBus.hpp) is a system which aims to facilitate the communication among entities, agents and other components since these are running within _SimMobility_ workers. 

The basic idea is to have a simple and static API for communication using messages and events. As explained also [here](Communication-Framework), the system differentiates the concept of a message and an event and it uses the following assumptions:

* **Message:** one-to-one communication

     > *e.g AgentA sends a message to AgentB*

* **Event:** one-to-many communication 

     > *e.g BusAgent notifies all passenger agents subscribed to the BUS_STOPPED event*

The figure below shows how _MessageBus_ is integrated within _SimMobility_ components. Internally, it injects on each _SimMobility_ worker the following extra components:

* **Input Queue:** Contains messages to be handled on the current thread context.
* **Output Queue:** Contains messages to dispatch to the correspondent thread context.
* **Event Publisher:** Used internally to manage events within the thread context.

_(**Note:** These components are injected automatically using [boost::thread_specific_ptr](http://www.boost.org/doc/libs/1_55_0/doc/html/thread/thread_local_storage.html) which means that the developer does not need to create/setup them.)_

![Figure 1: MessageBus architecture.](http://137.132.22.82:15012/simmob/images/7/7e/MessageBus.png)

_SimMobility_ has well defined cycles/ticks where at the end of each one the system has a bunch of [barriers](Parallel-Framework#barriers) which guarantee the synchronization among all workers/threads. When all threads are waiting on those barriers, it is possible to perform some actions in a _single thread apartment (using the main-thread)_ avoiding concurrency.

Thus, _MessageBus_ is taking advantage of this particularity of the system and basically the idea is that all messages produced within a cycle/tick are pushed into the **output queue** of the current thread context. **At the end of each cycle/tick** those messages are distributed to the corresponding **input queue** using the **main thread context** when this is on a single thread apartment "mode". At the very beginning of the next cycle/tick messages within **input queue** are processed in the correspondent thread context. _The direct consequence of this is that by default the system has **one cycle/tick delay to delivery messages**._

The system was built on this way because one of the major concerns was the use of locks to exchange messages among different thread contexts. _SimMobility_ aims to simulate millions of agents distributed by several workers/threads and locking could be a severe bottleneck.

## How to send a message

To send a message you need to follow these steps:

### 1. Define your [Message](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/message/Message.hpp) and [Message::MessageType](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/message/Message.hpp)

```c++
   #include "message/Message.hpp"
   
   //Message Type/ID
   const Message::MessageType MY_NEW_MSG = 1000;
   
   //Message data to exchange.
   class MyNewMessage : public messaging::Message {
      public:
         MyNewMessage(const std::string& data):data(data),priority(6){}
         virtual ~MyNewMessage(){}

         /**
          * Gets message data.
          * @return string with data value.
          */
         const std::string& getData() const{
            return data;
         }
            
      private:
         std::string data;
   };
```
_(**Note:** The `priority` definition is optional and by default it value is 5.)_

### 2. Implement the [MessageHandler](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/message/MessageHandler.hpp) interface

```c++
   #include "message/MessageHandler.hpp"
   
   class MyReceiver : public messaging::MessageHandler {
        public:
            MyReceiver(){}
            virtual ~MyReceiver(){}
            /*...*/
        protected:
            virtual void HandleMessage(messaging::Message::MessageType type, const messaging::Message& message){
               switch (type) {
                  case MY_NEW_MSG:
                  {
                     const MyNewMessage& msg = MSG_CAST(MyNewMessage, message);
                     // do something...
                     break;
                  }
                  default:break;
               };
            }
        };
    }
```

_(**Note:** `Entities` and `Agents` already implement `MessageHandler`. Your `Entity/Agent` doesn't need to implement it again and in that case you only need to override the method `HandleMessage`)_

### 3. Register/UnRegister an handler

```c++
   {  // Important: both calls Register and UnRegister **MUST** be called within the correct thread context.

      //Creates a new receiver.
      MyReceiver myReceiver;
      //Registers handler on message bus
      messaging::MessageBus::RegisterHandler(&myReceiver);

      //UnRegisters handler on message bus
      messaging::MessageBus::UnRegisterHandler(&myReceiver);
   }   
```
_(**Note 1:** `Register` and `UnRegister` **MUST** be called within the corresponding worker/thread context where handlers are running otherwise some exceptions shall be thrown.)_

_(**Note 2:** `Entities` and `Agents` are registered and unregistered automatically when they are assigned to a worker.)_

### 4. Post a message

```c++
   MessageBus::PostMessage(myReceiver, MY_NEW_MSG, MessageBus::MessagePtr(new MyNewMessage("msg data")));
```

Sometimes it's possible to have lot of messages being processed at the same time but they are updating some shared data (race-condition). To avoid this, the following call guarantees that the message is processed by the main-thread and consequently data is updated without concurrency problems.

```c++
   //processes the message on the main-thread
   MessageBus::PostMessage(myReceiver, MY_NEW_MSG, MessageBus::MessagePtr(new MyNewMessage("msg data")), true);
```

## How to subscribe/publish an event

As was mentioned previously, _MessageBus_ supports events for one-to-many communication. Basically, each _MessageBus_ worker/thread has one `EventPublisher` instance which is used to hold all listener subscriptions. 

Internally, to propagate events within the bus each event is converted into an internal message which distributes it _(cloning)_ for all workers/threads in the system. Consequentially, this message/event is delivered to all subscribers within worker/thread. In this way, it is guaranteed that events reach the correspondent subscriber even if publisher and subscribers are running within different workers/threads. 
 
To publish and subscribe an event you need to follow these steps:

### 1. Define your [EventId](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/event/args/EventArgs.hpp) and [EventArgs](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/event/args/EventArgs.hpp)

```c++
   #include "event/EventArgs.hpp"
   
   //Event Type/ID
   const event::EventId MY_NEW_EVENT = 2000;
   
   //Args to exchange
   class MyNewEventArgs : public event::EventArgs {
      public:
         MyNewEventArgs(const std::string& data):data(data){}
         virtual ~MyNewEventArgs(){}

         /**
          * Gets message data.
          * @return string with data value.
          */
         const std::string& getData() const{
            return data;
         }
            
      private:
         std::string data;
   };
```

### 2. Implement the [EventListener](https://github.com/smart-fm/simmobility/blob/master/dev/Basic/shared/event/EventListener.hpp) interface

```c++
   #include "event/EventListener.hpp"
   
   class MySubscriber : public event::EventListener {
        public:
            MySubscriber(){}
            virtual ~MySubscriber(){}
            /*...*/
        protected:
            virtual void onEvent(event::EventId eventId, event::Context ctxId,
                    event::EventPublisher* sender, const event::EventArgs& args){
               switch (eventId) {
                  case MY_NEW_EVENT:
                  {
                     const MyNewEventArgs& hmArgs = MSG_CAST(MyNewEventArgs, args);
                     // do something...
                     break;
                  }
                  default:break;
               };
            }
        };
    }
```

_(**Note:** `Entities` and `Agents` already implement `EventListener`. Your Entity/Agent doesn't need to implement it again and in that case you only need to override the method `onEvent`)_

### 3. Subscribe/UnSubscribe an event

```c++
   MySubscriber mySubscriber;
   //Subscribes to a global event with id = MY_NEW_EVENT.
   messaging::MessageBus::SubscribeEvent(MY_NEW_EVENT, nullptr, &mySubscriber);

   //UnSubscribe of a global event.
   messaging::MessageBus::UnSubscribeEvent(MY_NEW_EVENT, nullptr, &mySubscriber);
```

Optionally, you can subscribe and unsubscribe events within a context. This is very useful to filter the listeners which are going to receive events.

```c++
   MySubscriber mySubscriber;
   //Subscribes to the event MY_NEW_EVENT publish with the context &mySubscriber
   messaging::MessageBus::SubscribeEvent(MY_NEW_EVENT, &mySubscriber, &mySubscriber);

   //UnSubscribe an an event within a context
   messaging::MessageBus::UnSubscribeEvent(MY_NEW_EVENT, &mySubscriber, &mySubscriber);
```

The above example, this is equivalent to send a Message. However, this give us more flexibility. For example, We want to notify all passengers within a Bus to inform them that the bus has stopped. We could have something like:

```c++
   // only passengers within a BUS are notified.
   messaging::MessageBus::SubscribeEvent(BUS_STOPPED, bus, passenger);

   messaging::MessageBus::UnSubscribeEvent(BUS_STOPPED, bus, passenger);
```

### 4. Publish an event

```c++
   //publishes a global event
   MessageBus::PublishEvent(MY_NEW_EVENT, nullptr, MessageBus::EventArgsPtr(new MyNewEventArgs("evt-data")));
```

For the Bus & Passengers example we have something like:

```c++
   //publishes an event for all passengers within a bus
   MessageBus::PublishEvent(BUS_STOPPED, bus, MessageBus::EventArgsPtr(new BusStoppedArgs()));
```

As was mentioned previously, _MessageBus_ supports events for one-to-many communication. Basically, each _MessageBus_ worker/thread has one `EventPublisher` instance which is used to hold all listener subscriptions. 

Internally, to propagate events within the bus each event is converted into an internal message which distributes it _(cloning)_ for all workers/threads in the system. Consequentially, this message/event is delivered to all subscribers within worker/thread. In this way, it is guaranteed that events reach the correspondent subscriber even if publisher and subscribers are running within different workers/threads. 


## Limitations

_MessageBus_ is using [boost::thread_specific_ptr](http://www.boost.org/doc/libs/1_55_0/doc/html/thread/thread_local_storage.html) which for some platforms has some problems when you are working with other thread implementations. To avoid inconsistencies, you should use always boost threads. See [here](http://stackoverflow.com/questions/22448022/using-boostthread-specific-ptr-in-a-non-boost-thread). 

_MessageBus_ is totally dependent of _SimMobility_ barriers to guarantee consistence and avoid race conditions. Any change on _SimMobility_ barriers may have several consequences on _MessageBus_ system. A possible solution for this is the creation of a new barrier only for _MessageBus_.