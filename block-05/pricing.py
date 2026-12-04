from decimal import Decimal as D
def quote(input_tokens, output_tokens, cached_tokens=0):
    if any(type(x) is not int or x < 0 for x in (input_tokens, output_tokens, cached_tokens)) or cached_tokens > input_tokens:
        raise ValueError('invalid tokens')
    return (input_tokens-cached_tokens)*D('0.00003') + cached_tokens*D('0.0000006') + output_tokens*D('0.00012')
