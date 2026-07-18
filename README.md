
# QA Test an E-Commerce API

**Project Link:** [View Project](https://nextwork.ai/projects/8ba8914b-61c0-4cec-9e4c-83f67a04b80d)

**Author:** Bea Baldonado  
**Email:** baldonado.beanicole1013@gmail.com

---

![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_a9anyx5h)

## Project Overview

### Goals and approach

In this step, I'm setting up an isolated project environment so that I can create a new project with its testing libraries and design my own test suite with the testing packages. 

## Setting Up the Testing Environment

![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_qww3hick)

### Testing packages installed

I installed python virtual environment. 
>> python -m venv venv
>> venv\Scripts\activate 
which it will indicate that the python is virtual with a (venv) start in terminal. 

## Exploring the API with Postman

### Exploratory testing approach

In this step, I'm exploring API requests for an ecommerce site and observe it responses. Write test scripts to validate the response data. Then Run all request together using the Collection Runner. 

![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_7bt43hby)

### API response structure findings

I observed that the API returns the information within each data. Each product has fields including id, title, price, and other details. 

## Writing Automated Python Tests

### From manual to automated testing

In this step, I'm writing a reusable code/fixture that provides the API url so that I can call the function and use the url without retyping it every tests. 

I wrote 3 test functions that validates the products, categories and the details of a single products. 

I ran this command to see if the three test functions are passed. 
>> pytest tests/test_products.py -v 


![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_k0ui985q)

### Understanding test fixtures

The base_url fixture provides an easy access when testing multiple endpoints when using an api. 
It is in a seperated file which is conftest.py where we defined a function to return an API url and be able to call it instead of rewriting it for every tests.

It is session-scoped so that we dont call the api in every test. What the scope="session" does is for the test run to be fast and efficient. 

This fixature is used when a code doesnt change during the test. For this instance is the api call, since we are only going to be testing the data from that api. 

## Data-Driven Testing with Parametrize

### Scaling tests with parametrize

In this step, I'm using parametrize to the code logic when testing so that I can run the same test logic across the other test cases. 

![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_33gsnssj)

### Why parametrize beats repetition

The parametrize decorator generates multiple products and use the same logic code for those targeted products. 

This is better because we wont be creating multiple functions for a single data. Parametrized function can initialize multiple data in one line. 

>> @pytest.mark.parametrize ("product", [...]) 

This makes the code efficient and clean. Parametrize scales your coverage without scaling your code. We have made more test cases without writing a seperate code for them. 

## Negative Testing and Schema Validation

### Catching edge cases and contract violations

In this step, I'm writing negative tests so that I can catch requests that are invalid and see the result from API when it encountered a wrong inputs. 

I will add JSON schema that validates the structure whenever theres changes. 

### Negative tests vs. schema validation

A negative test checks the error handling of the data. This run test is where you verify the behavior of the system when the response is a bad input. 

The purpose of this for the businesses is that it makes the system resilient. Knowing that during in the development, we have already break it and made changes so that customers can do wahtever in the system and it will remain 100% safe that it wont crash. 

While schema validation checks the whole structure of the data schema. This verifies the structure data of the response and check the existing schema structure if it has the correct data types. 

Changes are constantly made in development. The schema validation testing helps the developers / testers to efficiently locate an error from responses. 

After creating tests, happy path, the negative tests and the scheme validation, I run all the tests with a single command in the terminal. 


>> pytest tests/ -v

## Testing the Authentication Flow

![Image](https://nextwork.ai/passionate_violet_adorable_toutouwai/uploads/8ba8914b-61c0-4cec-9e4c-83f67a04b80d_19y5rgit)

### Chaining authenticated requests

In this project extension, I learned that authentication testing involves validation of login credentials using a JWT token. This is when you need to login first before getting the data. So having an authentication chain helps to automate its process for testing data and run smoothly from there. 

It has chain link process. Login, Extract a token from the response (Using postman, server will give a JWT token), using python code, split the token into three segments: header, payload and signature. 
The first 2 parts is validated and decoded using base64.
then eventualy, use that token to get private user data. and then the token will validate the token to give your requests and send you the data.

## Reflections and Key Takeaways

### Tools and concepts mastered

The key tools I used include 
Postman for API GUI requests
Cursor IDE
Python virtual environment
Pytest
Git/Github

Key concepts I learnt include
> Session
> Difference of negative testing and validation shema
> Parametrize data tests
> Assert function
> Using fixture and session scopes
> JWT Token Structure
> Authentication chain
> API 


### Time and challenges

This project took me approximately 2 days. 
The most challenging part was configuring the JWT token. I learned how the token is important into such system that requires logging in accounts. 

### Looking ahead

I did this project today to learn how to create test suites for validating api requests and the authentication validation process by automation. 

In this project, I learned and understood the fundamental process of validation of data and the importance of negative testing on such systems.

Another skill I want to learn is authentication process in context of payment systems/feature. But for now, i want to learn more about the test validations and other test automation to execute from logging in on account and other test cases to create from there. 

---

*Built with [NextWork](https://nextwork.ai) - [View this project](https://nextwork.ai/projects/8ba8914b-61c0-4cec-9e4c-83f67a04b80d)*
