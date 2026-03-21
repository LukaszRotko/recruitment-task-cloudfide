*** Settings ***
Library    VirtualColumnLibrary.py
Library    Collections


*** Test Cases ***

Sum of two columns
    ${df}=    Create DF    [[1,1],[1,1]]    ["label_one","label_two"]
    ${df2}=    Add Virtual    ${df}    label_one+label_two    label_three
    ${vals}=    Column Values    ${df2}    label_three
    ${exp}=    Evaluate    [2,2]
    Lists Should Be Equal    ${vals}    ${exp}


Multiplication
    ${df}=    Create DF    [[1,1],[1,1]]    ["label_one","label_two"]
    ${df2}=    Add Virtual    ${df}    label_one * label_two    label_three
    ${vals}=    Column Values    ${df2}    label_three
    ${exp}=    Evaluate    [1,1]
    Lists Should Be Equal    ${vals}    ${exp}


Subtraction
    ${df}=    Create DF    [[1,1],[1,1]]    ["label_one","label_two"]
    ${df2}=    Add Virtual    ${df}    label_one - label_two    label_three
    ${vals}=    Column Values    ${df2}    label_three
    ${exp}=    Evaluate    [0,0]
    Lists Should Be Equal    ${vals}    ${exp}


Invalid new column name
    ${df}=    Create DF    [[1,2]]    ["label_one","label_two"]
    ${df2}=    Add Virtual    ${df}    label_one + label_two    label3
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Invalid column in df
    ${df}=    Create DF    [[1,2]]    ["label-one","label_two"]
    ${df2}=    Add Virtual    ${df}    label-one + label_two    label
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Invalid operator
    ${df}=    Create DF    [[1,2]]    ["a","b"]
    ${df2}=    Add Virtual    ${df}    a / b    c
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Missing column
    ${df}=    Create DF    [[1]]    ["a"]
    ${df2}=    Add Virtual    ${df}    a + b    c
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


String columns
    ${df}=    Create DF    [["a","b"]]    ["a","b"]
    ${df2}=    Add Virtual    ${df}    a + b    c
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


NaN values
    ${df}=    Evaluate    __import__("pandas").DataFrame([[1,None]],columns=["a","b"])
    ${df2}=    Add Virtual    ${df}    a + b    c
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Column order
    ${df}=    Create DF    [[1,2]]    ["a","b"]
    ${df2}=    Add Virtual    ${df}    a + b    c
    ${order}=    Column Order    ${df2}
    ${exp}=    Evaluate    ["a","b","c"]
    Lists Should Be Equal    ${order}    ${exp}


Overwrite column
    ${df}=    Create DF    [[1,2]]    ["a","b"]
    ${df2}=    Add Virtual    ${df}    a + b    a
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Empty dataframe
    ${df}=    Evaluate    __import__("pandas").DataFrame(columns=["a","b"])
    ${df2}=    Add Virtual    ${df}    a + b    c
    ${empty}=    Is Empty    ${df2}
    Should Be True    ${empty}


Spacing test
    ${df}=    Create DF    [[1,2]]    ["a","b"]
    ${role}=    Set Variable    a + b
    ${df2}=    Add Virtual    ${df}    ${role}    c
    ${vals}=    Column Values    ${df2}    c
    ${exp}=    Evaluate    [3]
    Lists Should Be Equal    ${vals}    ${exp}

Always fail test
    Fail    This test always fails


Always skip test
    Skip    This test always skips