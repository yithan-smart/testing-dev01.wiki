## New Feature Development

1. [New Feature Request Form](https://drive.google.com/open?id=12tL7EspVxSOs0duWRpctNN5-gIflxhaf4IhTqUxglHY) must include the design document and Test case document in wiki

2. [New Feature Implementation Form](https://docs.google.com/forms/d/1r3XiLeuVIPg_u1x5LinpSY3z3_aRaFYnLS5HLeGo_4s/edit) must include implementation design document in wiki and task time line

**ARA: why the two above instead of just one merging both forms?**
<br>**KB: This is to ensure for a bigger feature request the implementation document is prepared**

3. Develop the feature and submit the branch along with Unite Test Result (by developer)
> **Unit testing** must include the following tests

***
* **Functionality** (code is producing the expected result in the corresponding level (ST/MT/ST+MT/LT)
* **Crashing** (must test the feature with Virtual city + SG + Boston)
* **Boundary** (If a range of values are specified then the software need to test the extreme conditions)
* **Modularity** (Each function should not be longer than 50-60 lines of code)
* **Re-usablility** (The code must be able to use for different set of data)
* **Memory Usage** (To ensure memory is de-allocated properly)
<br><br>Must Submit [Unit Test Case Result Form](https://docs.google.com/forms/d/1BR6wkLfyHMLYRQGdW9RjLyhBoQ-HZg1eHniHa1VpSB0/edit). 
***
4. Modeler (or feature requester) must test the branch and produce the Functional test result
> **Functional testing** will include the following
***
* **Validation** (must produce the required output and validate them to ensure the module is producing meaningful result)
* **Usability** (to ensure the parameters are easily able to configure either through XML file or LUA file)
* **Acceptance** (code must produce meaningful and consistent result for Virtual City + Singapore + Boston data)
<br><br> Must submit [Functional Test Form](https://docs.google.com/forms/d/1Lu3rF4OXugAEE-UYV7MZNJGFj2cjnOlk3mVj7zprKeA/edit)
***
5. There should be a joint code review by modeler and developer for explaining and understanding the code and to make sure 
- the code is easily readable and understandable by the external user
- Listing any known issue 

6. Developer now should merge the '**Master Branch**' into his branch and follow the Test Case document 

7. After the step 6 developer should issue a '**Pull Request**'

8. Code reviewer must ensure 
- the code is as per the [coding standard](https://github.com/smart-fm/simmobility/wiki/Coding-Standard), 
- presence of documentation comments, 
- suggest ways to improve the implemented code

9. After the Review comments are addressed by the developer the software is ready for the 'Integration Testing'
> **Integration Testing** must ensure
***
- **Robustness** (the software must be tested with different combination of configuration for Virtual City + Singapore + Boston and it shouldn't crash)
- **Performance** (the software must not degrade it's run time significantly) 

Code Reviewer must submit [Integration Test Form](https://docs.google.com/forms/d/e/1FAIpQLSdZpL9ULj1y-N8n5kfkdC11BZUVv80qfeAEWuG2t-kVB0Wn4A/viewform?c=0&w=1)


**AA: It is helpful to add a hypelink for "Debug flag implemented" to the wiki page explaining how to use this flag. The same for "coding standard" . In addition to the const syntax, we could also enforce the correct use of passing parameters by reference instead of by values, i.e. using the &**

**AA: We could take into consideratiin 3 run times: i) runtime of tge latest master branch (without the new dmfubctionality), runtime of the new code with the functionality disabled, runtime with the functionality enabled. We could ask to enter dieectly the values of the runtime instead of a simple yes/no answer, which may tempte to answer "yes, that's ok", without seriously running the tests**

** I made the changes in the form please review
***

10. After the integration testing the code should be merged with Master Branch and submit to the modeler for 'User Acceptance Testing'
> **User Acceptance Testing** must include the following
***
* **Existing functionality** (existing features must produce the same result before adding the new feature)
* **New Functionality** (new features are working properly and the simulation statistics are meaningful)

Must log the issues in the issue list if any of the above test fails otherwise must produce a [User Acceptance Document] --Need to discuss the format of this document
***


## Existing Features Review Process

For the existing code steps 4,5,8 and 9 must be repeated to ensure the robustness of the software after tagging a version from the master branch.

### Pre-day
* Existing Pre-day + Generic implementation (Nishant + Arun)
* Code Re-structing (Aditi + Kakali)
* Two-stage Grammar based implementation (Nishant + Bathen) 

### Within-day
* Choice-set generation (Andrea + Neeraj[Private] + JJD[Public])
* Private Route Choice (Arun + Ravi + Neeraj]
* Public Route Choice (Ravi + Arun + JJD) 

### Supply
* Private Traffic Movement (Arun + Ravi + Bala's replacement)
* Bus Movement (Arun + Ravi + JJD)
* MRT Movement 

### Controls
* Bus Controller (Ravi + Arun + JJD)
* Rail Controller
* Mobility Service Controller (Andrea + Pankaj[ST] + Neeraj[MT])


## Automatic tools / Continuous Integration (CI) / Continuous Testing (CT)
The following tools should be evaluated:
* Jenkins: every time a new code is pushed, Jenkins automatically builds and runs tests
* CLion
* [PMD](http://pmd.github.io): to check code quality (no copy&paste code, etc.)
* [Valgrind](http://www.cprogramming.com/debugging/valgrind.html): to check if memory is correctly handled (no memory leaks,etc.)
    * We can run each test using valgrind and ouputting its results as an xml file. We can check whether i) the number of allocs == number of frees, there are ii) invalid writes, iii) uninitialized values
* Google test: should the tests be the ones we proposed in [Consistency Checks Requirements](https://docs.google.com/document/d/1YzKZXJIQkTMf3P-oqWKlEwy3YesbLd4cy6ni3z6lhRk/edit)?