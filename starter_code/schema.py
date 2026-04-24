from pydantic import BaseModel, Field

# ==========================================
# ROLE 1: LEAD DATA ARCHITECT
# ==========================================

class UnifiedDocument(BaseModel):
    """
    Hệ thống cần 6 trường thông tin chuẩn (document_id, source_type, author, category, content, timestamp). 
    TODO: Khai báo các trường với kiểu dữ liệu str ở dưới.
    """
    # Khai báo các trường ở đây...
    document_id: str = Field(..., description="Unique identifier for the document")
    source_type: str = Field(..., description="Type of the source")
    author: str = Field(..., description="Author of the document")
    category: str = Field(..., description="Category of the document")
    content: str = Field(..., description="Content of the document")
    timestamp: str = Field(..., description="Timestamp of the document creation or update")

