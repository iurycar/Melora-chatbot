from dataclasses import dataclass

@dataclass
class ChatRequest:
    user_id: str
    message: str

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'message': self.message
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            raise ValueError("Dados inválidos para criar ChatRequest")

        if 'user_id' not in data or 'message' not in data:
            raise ValueError("Campos obrigatórios ausentes em ChatRequest")

        if not isinstance(data['user_id'], str) or not isinstance(data['message'], str):
            raise ValueError("Campos 'user_id' e 'message' devem ser strings")
        
        return cls(
            user_id=data.get('user_id', ''),
            message=data.get('message', '')
        )

@dataclass
class ChatResponse:
    response: str
    chat_mode: str

    def to_dict(self):
        return {
            'response': self.response,
            'chat_mode': self.chat_mode
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            raise ValueError("Dados inválidos para criar ChatResponse")

        if 'response' not in data or 'chat_mode' not in data:
            raise ValueError("Campos obrigatórios ausentes em ChatResponse")

        if not isinstance(data['response'], str) or not isinstance(data['chat_mode'], str):
            raise ValueError("Campos 'response' e 'chat_mode' devem ser strings")
        
        return cls(
            response=data.get('response', ''),
            chat_mode=data.get('chat_mode', '')
        )

@dataclass
class ChatPayload:
    user_id: str
    message: str
    chat_mode: str

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'message': self.message,
            'chat_mode': self.chat_mode
        }

    @classmethod
    def from_dict(cls, data):
        if not data:
            raise ValueError("Dados inválidos para criar ChatPayload")

        if 'user_id' not in data or 'message' not in data or 'chat_mode' not in data:
            raise ValueError("Campos obrigatórios ausentes em ChatPayload")

        if not isinstance(data['user_id'], str) or not isinstance(data['message'], str) or not isinstance(data['chat_mode'], str):
            raise ValueError("Campos 'user_id', 'message' e 'chat_mode' devem ser strings")
        
        return cls(
            user_id=data.get('user_id', ''),
            message=data.get('message', ''),
            chat_mode=data.get('chat_mode', '')
        )