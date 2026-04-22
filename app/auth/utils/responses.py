from flask import jsonify

class ApiResponse:
    def __init__(self,status, message,data=None,code=200):
        self.status = status
        self.message = message
        self.data = data
        self.code = code


    def to_json(self):
        # Convert the Apiresponse object to a JSON response
        response_dict = {
            'status': self.status,
            'message': self.message,
        }
        if self.data is not None:
            response_dict['data'] = self.data

        return jsonify(response_dict), self.code