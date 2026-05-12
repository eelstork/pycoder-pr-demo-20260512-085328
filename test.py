from fizzbuzz import fizzbuzz

def test():
    result = fizzbuzz(15)
    assert result[2] == 'Fizz'
    assert result[4] == 'Buzz'
    assert result[14] == 'FizzBuzz'
    assert result[0] == '1'
    print('OK')

if __name__ == "__main__":
    test()
