# Day 12: Introduction to n8n

n8n is a visual automation tool where I connect nodes, and each node does one job.

## Triggers
A trigger starts a workflow. Examples are Manual, Schedule, Webhook and Chat Trigger.

## Nodes
Action nodes run after the trigger, following the connections. The Basic LLM Chain is a root node, and the Groq Chat Model is its sub-node.

## JSON items
Nodes pass data as an array of items, each holding a `json` object.

## Expressions
Expressions read data from the incoming item. `{{ $json.title }}` reads the title, and `{{ $json.extract.slice(0, 800) }}` keeps the first 800 characters.

## Credentials
My API key is saved as an n8n credential, not typed into the workflow nodes.

## My workflow
Manual Trigger -> HTTP Request (Wikipedia) -> Edit Fields -> Basic LLM Chain (Groq)

## What I noticed
The default Groq model was not in my list, so I switched to openai/gpt-oss-20b.
