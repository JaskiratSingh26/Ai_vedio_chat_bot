# RAG Video Search Application

A Retrieval-Augmented Generation (RAG) application that searches through video transcripts using ChromaDB and provides AI-powered responses via Mistral API.

## Architecture

- **Backend**: FastAPI with ChromaDB for vector storage
- **Frontend**: React with Tailwind CSS
- **AI**: Mistral API for natural language processing
- **Database**: ChromaDB for vector embeddings

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Mistral API key

### 1. Environment Setup

Copy the environment file and update with your API key:

```bash
cp .env.example .env
# Edit .env and add your Mistral API key
```

### 2. Deploy with Docker

```bash
# Build and start all services
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

### 3. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Manual Deployment

### Backend Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the backend
uvicorn Rag_api:app --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd front-end

# Install dependencies
npm install

# Start development server
npm start

# Or build for production
npm run build
```

## API Endpoints

### POST /get-message

Request body:
```json
{
    "user_query": "your search query here"
}
```

Response:
```json
{
    "status": "success",
    "data": "AI-generated response based on video content"
}
```

## Project Structure

```
AI_bot/
├── Rag_api.py              # FastAPI backend
├── Vector_data_chunks.json  # Video transcript data
├── vector_storage_jaskirat/ # ChromaDB vector storage
├── requirements.txt         # Python dependencies
├── Dockerfile              # Backend Docker configuration
├── docker-compose.yml      # Multi-service deployment
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── front-end/              # React frontend
    ├── src/
    ├── public/
    ├── package.json
    └── Dockerfile          # Frontend Docker configuration
```

## Production Deployment

### Using Docker Compose (Recommended)

1. Set up production environment variables
2. Run: `docker-compose -f docker-compose.yml up -d --build`

### Cloud Deployment Options

- **AWS**: Deploy to ECS or EC2 with Docker
- **Google Cloud**: Use Cloud Run or GKE
- **Azure**: Deploy to Container Instances or AKS
- **Heroku**: Use Container Registry

### Environment Variables for Production

- `MISTRAL_API_KEY`: Your Mistral API key (required)
- `BACKEND_HOST`: Backend host (default: 0.0.0.0)
- `BACKEND_PORT`: Backend port (default: 8000)
- `REACT_APP_API_URL`: Frontend API URL

## Monitoring and Scaling

- Use Docker health checks for monitoring
- Scale backend instances behind a load balancer
- Consider using managed database services for ChromaDB in production
- Implement logging and monitoring solutions

## Security Considerations

- Never commit API keys to version control
- Use HTTPS in production
- Implement rate limiting for API endpoints
- Consider authentication for production use
- Validate and sanitize all user inputs

## Troubleshooting

### Common Issues

1. **Port conflicts**: Ensure ports 3000 and 8000 are available
2. **API key errors**: Verify Mistral API key is correctly set
3. **Database issues**: Check ChromaDB storage permissions
4. **Memory issues**: Monitor Docker container memory usage

### Logs

```bash
# View backend logs
docker-compose logs backend

# View frontend logs
docker-compose logs frontend

# View all logs
docker-compose logs
```

## Development

### Adding New Videos

1. Process video transcripts and add to `Vector_data_chunks.json`
2. Update ChromaDB embeddings as needed
3. Restart the backend service

### Customizing AI Responses

Modify the `generate_mistral_summary` function in `Rag_api.py` to adjust response formatting and behavior.

## License

This project is for educational purposes. Please ensure you have proper licenses for any video content used.
