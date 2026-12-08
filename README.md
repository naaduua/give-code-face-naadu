# give-code-face-naadu
Name: Naa-Adu Aplerh, 52872029
Cohort C
Grade Checker App

This README details a few things. It covers how to run my code main.py, it covers my app link, it features a few testing values and it features my personal experience whilst doing this assignment. 

In order for someone to run main.py, they need to install Python. I used version 3.15.2 to create and run this code so anyone who wants to test this code would need to download Python 3 or open the file in Thonny.
From there, you click on Run and enter all your necessary details as the program requires.

Below is the link to the app itself 
https://ashesei-grade-compass.lovable.app/#

Each test uses 3 courses. Marks are entered as course 1, course 2, course 3.
| # | Test type | Marks entered |  output |
|---|-----------|---------------|-------------------------------------|
| 1 | Normal | 85, 72, 60 | A Distinction, B Good, C Barely Satisfactory. Passed 3/3. Average 72.33. GPA 3.0 | |
| 2 | Boundary (exactly 50) | 50, 90, 80 | D Weak Pass, A+ Excellent, A Distinction. Passed 3/3. Average 73.33. GPA 3.0 | |
| 3 | Boundary (fail range) | 49, 55, 40 | E Fail, D+ Weak Pass, E Fail. Passed 1/3. Average 48.0. GPA 0.83 | |
| 4 | Bad input | 70, -5, 80 | "Invalid mark entered. Marks must be between 0 and 100." No results shown | |
| 5 | Extremes | 100, 0, 39 | A+ Excellent, F Fail, F 

Within the app, The part most recognisable is where you enter your course names and course marks. This was the first set of inputs I coded, what changed was lovable added a dial scroll such that instead of manually typing, you can click to search for the number. 
During one testing point, I had made a mistake in my code, when I was defining the remark for "D+" so the python code was giving an empty remark whenever I tested with a mark within that range. I then consulted Claude in order to rectify my m mistake. This was done before the app itself was developed. 
At no point in my testing were the app output and the python output different. This is because lovable has a feature that allows for bug fixes so before I published the app, lovable had fixed any mistakes I may not have noticed. I attempted using bolt new but the portion where students can save their history was glitching which was what led me to switch to lovable since at that point my code was running smoothly.  
Lovable added a section where students can add an additional course, apart from the initial 3 I provided for in my code, this was not part of my prompting, it also added a sign in page which I didn't ask for when prompting. It was a welcome addition as it caters to all students making the app friendly to all student and parent users. 
I initially intended for this app to be used by Ashesi students, but with the addition of the sign-in page and the option to add additional courses, the app has become friendly to all types of students who can access technology. I would first improve upon the memory and sign-in page before offering it to students as it tends to forget their information meaning for now they can't sync across devices or use biometric logins. 
