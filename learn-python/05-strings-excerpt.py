import array
print('****************************************************************************************************')
print('strings-excerpt')
print('****************************************************************************************************')


import textwrap


input_text = textwrap.dedent(
"""

    
    Summary of changes:
    - Updated auth middleware

    [STUB] Skipping external webhook
    - Added unit tests for token expiry
    - 2 empty lines below


    - last line


""")

# taken from mvf
def _excerpt(text: str, max_lines: int = 30) -> list | str:
    # original input
    print('INPUT: \n', input_text)

    # strip - leading and trailing /n and space is removed
    test = text.strip()
    print('STRIPPED: \n', test)

    # create a list
    test = test.splitlines()
    print('LINES: \n', test)

    # remove stubs and ...
    # test = [l for l in test if l.strip() and not l.startswith("[STUB]")]
    # if len(test) <= max_lines:
    #     return "\n".join(test)
    # test = "\n".join(test[:max_lines]) + f"\n\n_(truncated — {len(test)} lines total)_"

    return test 


output_text = _excerpt(input_text)
