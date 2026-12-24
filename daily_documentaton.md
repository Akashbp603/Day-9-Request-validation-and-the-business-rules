Negative Test Matrix
    test ID         Scenaro.                 test input              expected result
    NT01            Missing mobile         field omitted        422 eror
                    name
        
    02             Wrong price typed       prie is abc              422
    03             empty mobile name       name "spaces"            400            
    04              zero price                 pice=0               400
    05              negative price              -100                400
    06              negative quantity             -5                400
    07              invalid bussiness values      price and         400
                                                quantity is in -    

    by negative testing understand  that applicatio rejects the request that o not satisfy the defined requirements


    Acceptance criterias are follows
    1. it shoud accept a valid name of mobile
    2 price must be in numeric value
    3 quantity must be integer
    4 Mobile name is required
    5 empty on mbile name must be reject
    6 price should be more than zero
    7 qantity cannot be neagtive
    8 zero qunatity allowd
    9 missing fields and incorrect data typesmust be rejected by schema validation
    10 business validation must be reject invalid things
    11 it should return the appropriate errors 
    12 valid request must be recieve a suces response.