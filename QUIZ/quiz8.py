# Write a function str_replace that takes three arguments, all strings.
# - The first argument is a string that you will replace substrings of
# - The second argument is the substring to replace
# - The third argument is the replacement substring
# Don't use the built in find or replace string methods


# you can run `python -m doctest -vf quiz.py` at the command line to test your code

# when finished, run `tar -cvf completed_quiz.tar quiz.py` to make a tarball to submit


def str_replace(in_str: str, to_replace: str, replacement: str) -> str:
    """
    >>> str_replace("ABCD", "A", "X")
    'XBCD'
    >>> str_replace("ABAD", "A", "X")
    'XBXD'
    >>> str_replace("entertainment", "nt", "NT")
    'eNTertainmeNT'
    >>> str_replace("ABCD", "CD", "EE")
    'ABEE'
    """
	# your code here
    A = ""
    

    for i in range(0,len(in_str)-(len(to_replace)-1),1):
        #print(in_str[i:i+2])
        if in_str[i:i+len(to_replace)] == to_replace:
            
            A += replacement  
            i = (len(to_replace)-1) + i
        else:
            A += in_str[i]
            
        
    return  A

print(str_replace("ABCD", "A", "X"))
print(str_replace("ABAD", "A", "X"))
print(str_replace("entertainment", "nt", "NT"))
print(str_replace("ABCD", "CD", "EE"))
print(str_replace("ABCD", "BCD", "EEE"))
