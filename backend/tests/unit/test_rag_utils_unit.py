import pytest
import sys
import os
from unittest.mock import MagicMock, patch

# Add backend to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

# Mock QdrantClient and genai BEFORE importing rag_utils
with patch('qdrant_client.QdrantClient') as MockQdrant, \
     patch('google.generativeai.configure') as MockGenAI:
    
    import rag_utils

@pytest.mark.asyncio
async def test_sync_project_to_qdrant_success():
    project_data = {
        "_id": "507f1f77bcf86cd799439011",
        "title": "Test Project",
        "description": "Test Description",
        "tags": ["React", "Python"]
    }

    # Mock dependencies using patch.object
    with patch.object(rag_utils, 'qdrant_client') as mock_qdrant, \
         patch.object(rag_utils, 'GOOGLE_API_KEY', 'fake_key'), \
         patch('google.generativeai.embed_content') as mock_embed:
        
        mock_embed.return_value = {'embedding': [0.1, 0.2, 0.3]}
        
        await rag_utils.sync_project_to_qdrant(project_data)
        
        # Verify Embed called
        mock_embed.assert_called_once()
        
        # Verify Qdrant Upsert called
        headers, kwargs = mock_qdrant.upsert.call_args_list[0] if mock_qdrant.upsert.call_args_list else ((), {})
        # Note: call_args returns (args, kwargs)
        
        mock_qdrant.upsert.assert_called_once()
        
        # Verify arguments
        args, kwargs = mock_qdrant.upsert.call_args
        assert kwargs['collection_name'] == "projects"
        assert len(kwargs['points']) == 1
        point = kwargs['points'][0]
        assert point.payload['metadata']['title'] == "Test Project"

@pytest.mark.asyncio
async def test_delete_project_from_qdrant():
    mock_qdrant = MagicMock()
    rag_utils.qdrant_client = mock_qdrant
    rag_utils.GOOGLE_API_KEY = "fake_key"
    
    project_id = "507f1f77bcf86cd799439011"
    
    await rag_utils.delete_project_from_qdrant(project_id)
    
    mock_qdrant.delete.assert_called_once()
    args, kwargs = mock_qdrant.delete.call_args
    assert kwargs['collection_name'] == "projects"
