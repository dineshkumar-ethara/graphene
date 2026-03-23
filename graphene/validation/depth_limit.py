try:
    from re import Pattern
except ImportError:
    from typing import Pattern
from typing import Callable, Dict, List, Optional, Union, Tuple
from graphql import GraphQLError
from graphql.validation import ValidationContext, ValidationRule
from graphql.language import DefinitionNode, FieldNode, FragmentDefinitionNode, FragmentSpreadNode, InlineFragmentNode, Node, OperationDefinitionNode
from ..utils.is_introspection_key import is_introspection_key
IgnoreType = Union[Callable[[str], bool], Pattern, str]

def depth_limit_validator(max_depth: int, ignore: Optional[List[IgnoreType]]=None, callback: Optional[Callable[[Dict[str, int]], None]]=None):
    pass

def get_fragments(definitions: Tuple[DefinitionNode, ...]) -> Dict[str, FragmentDefinitionNode]:
    pass

def get_queries_and_mutations(definitions: Tuple[DefinitionNode, ...]) -> Dict[str, OperationDefinitionNode]:
    pass

def determine_depth(node: Node, fragments: Dict[str, FragmentDefinitionNode], depth_so_far: int, max_depth: int, context: ValidationContext, operation_name: str, ignore: Optional[List[IgnoreType]]=None) -> int:
    pass

def is_ignored(node: FieldNode, ignore: Optional[List[IgnoreType]]=None) -> bool:
    pass