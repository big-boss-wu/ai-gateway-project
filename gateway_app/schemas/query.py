# gateway_app/schemas/query.py

from pydantic import BaseModel, Field


class AIQueryRequest(BaseModel):
    """
    定义 AI 查询请求的数据模型 (Schema)。
    FastAPI 将会用它来自动进行数据校验、转换和生成API文档。
    这就像一份合同，规定了前端必须发送什么样的数据过来。
    """

    # 定义一个名为 'query' 的字段
    # - 它的类型必须是字符串 (str)
    # - Field(..., min_length=1) 是一个校验规则，确保这个字符串不能为空。
    # - '...' 是 Pydantic 中表示此字段为“必需”的特殊写法。
    query: str = Field(..., min_length=1, description="用户的 AI 查询语句")

    # 我们还可以定义一些未来可能用到的可选字段
    # - | None 表示这个字段的值可以是字符串，也可以是 None (不存在)
    # - default=None 表示如果前端不提供这个字段，它的默认值就是 None。
    model_name: str | None = Field(default=None, description="可选：指定要调用的AI模型名称")