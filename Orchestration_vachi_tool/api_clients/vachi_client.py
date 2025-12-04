# """
# Unified API Client for Vachi.ai Tools
# UPDATED: Added Directory Maker ZIP file support
# UPDATED: Added Cover Letter Crafter Tool (port 5010)
# """

# import requests
# import yaml
# import logging
# import os
# from pathlib import Path
# from typing import Dict, Any, Optional, List

# logger = logging.getLogger(__name__)


# class VachiAPIClient:
#     """Unified API client for all Vachi.ai tools"""

#     def __init__(self, catalog_path: Optional[str] = None):
#         if catalog_path is None:
#             catalog_path = Path(__file__).parent / 'tool_catalog.yaml'

#         # If catalog exists, load it; otherwise use hardcoded config
#         if Path(catalog_path).exists():
#             with open(catalog_path, 'r') as f:
#                 catalog = yaml.safe_load(f)
#                 self.tools = {tool['id']: tool for tool in catalog['tools']}
#         else:
#             # Hardcoded configuration (fallback)
#             logger.warning("tool_catalog.yaml not found, using hardcoded configuration")
#             self.tools = self._get_default_tools()

#         self.session = requests.Session()
#         self.session.headers.update({'User-Agent': 'VachiAI-ChatAssistant/1.0'})

#         logger.info(f"✅ VachiAPIClient initialized with {len(self.tools)} tools")

#     def _get_default_tools(self) -> Dict[str, Dict[str, Any]]:
#         """
#         Default tool configuration (used if tool_catalog.yaml not found)
#         """
#         return {
#             'accufund_formatter': {
#                 'id': 'accufund_formatter',
#                 'name': 'Accufund Formatter',
#                 'description': 'Format Excel files for Accufund accounting system import',
#                 'category': 'accounting',
#                 'base_url': 'http://localhost:5000',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5000
#             },
#             'tracker_1099': {
#                 'id': 'tracker_1099',
#                 'name': '1099 Tracker',
#                 'description': 'Track and classify vendors for 1099 tax reporting',
#                 'category': 'tax',
#                 'base_url': 'http://localhost:5001',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5001
#             },
#             'directory_maker': {
#                 'id': 'directory_maker',
#                 'name': 'Directory Maker',
#                 'description': 'Creates formatted directories from Excel/CSV/ZIP data',
#                 'category': 'document_generation',
#                 'base_url': 'http://localhost:3000',
#                 'api_endpoint': '/api/v1/execute',
#                 'info_endpoint': '/api/v1/info',
#                 'health_endpoint': '/health',
#                 'http_method': 'POST',
#                 'port': 3000,
#                 'required_params': ['file'],
#                 'optional_params': ['directory_type', 'output_format', 'template']
#             },
#             'gl_comparison': {
#                 'id': 'gl_comparison',
#                 'name': 'GL Comparison Tool',
#                 'description': 'Compare AP Aging with General Ledger to identify discrepancies',
#                 'category': 'accounting',
#                 'base_url': 'http://localhost:5003',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5003
#             },
#             'capital_outlay': {
#                 'id': 'capital_outlay',
#                 'name': 'Capital Addition Sampling & Testwork',
#                 'description': 'Comprehensive capital expenditure analysis and audit workpaper generation',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5005',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5005
#             },
#             'audit_liability': {
#                 'id': 'audit_liability',
#                 'name': 'Audit Liability Tool',
#                 'description': 'Analyze subsequent period payments to identify unrecorded liabilities',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5006',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5006
#             },
#             'soc1_process_control': {
#                 'id': 'soc1_process_control',
#                 'name': 'SOC-1 Process Control Analysis',
#                 'description': 'AI-powered document processing for SOC-1 audit controls with OCR and N8N integration',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5007',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5007
#             },
#             'securities_deposits': {
#                 'id': 'securities_deposits',
#                 'name': 'Securities Deposits Analysis',
#                 'description': 'AI-powered analysis of securities deposits for audit purposes',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5008',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5008
#             },
#             'rrf_generator': {
#                 'id': 'rrf_generator',
#                 'name': 'RRF Generator',
#                 'description': 'Generate Letter of Instruction from RRF-1 PDF forms by extracting data and populating Word templates',
#                 'category': 'tax',
#                 'base_url': 'http://localhost:5009',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5009
#             },
#             'cover_letter_crafter': {
#                 'id': 'cover_letter_crafter',
#                 'name': 'Cover Letter Crafter',
#                 'description': 'Generate tax return cover letters from Excel data containing Form 990 instructions',
#                 'category': 'tax',
#                 'base_url': 'http://localhost:5010',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5010
#             },
#             'rm_testwork': {
#                 'id': 'rm_testwork',
#                 'name': 'R&M Testwork Agent',
#                 'description': 'Audit tool for Repair & Maintenance expense testing to identify potential capitalization errors',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5011',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5011
#             },
#             'je_testwork': {
#                 'id': 'je_testwork',
#                 'name': 'Journal Entry Testwork Agent',
#                 'description': 'AI-powered audit tool for journal entry risk analysis, sample selection, and workpaper generation',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5012',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5012
#             },
#             'prepaid_expense_analysis': {
#                 'id': 'prepaid_expense_analysis',
#                 'name': 'Prepaid Expense Analysis',
#                 'description': 'Analyze prepaid expenses by comparing GL, TB, and invoice data',
#                 'category': 'audit',
#                 'base_url': 'http://localhost:5013',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/api/v1/health',
#                 'port': 5013
#             },
#             'rrf_status_tracker': {
#                 'id': 'rrf_status_tracker',
#                 'name': 'RRF Status Tracker',
#                 'description': 'Check charity registration status for multiple EINs and update Monday.com',
#                 'category': 'compliance',
#                 'base_url': 'http://localhost:5015',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5015
#             },
#             'budget_preparation': {
#                 'id': 'budget_preparation',
#                 'name': 'Budget Preparation Assistance',
#                 'description': 'AI-powered budget preparation with MongoDB storage, file handling, and Gemini recommendations',
#                 'category': 'financial_management',
#                 'base_url': 'http://localhost:5016',
#                 'api_endpoint': '/api/budgets',
#                 'http_method': 'POST',
#                 'health_endpoint': '/api/health',
#                 'port': 5016
#             },
#             'py_mapper_990': {
#                 'id': 'py_mapper_990',
#                 'name': '990 PY Mapper',
#                 'description': 'Process Excel files for 990 Prior Year mapping (SOR, SOFE, SOFP sheets)',
#                 'category': 'tax',
#                 'base_url': 'http://localhost:5017',
#                 'api_endpoint': '/api/v1/execute',
#                 'http_method': 'POST',
#                 'health_endpoint': '/health',
#                 'port': 5017
#             }
#         }

#     def get_tool_info(self, tool_id: str) -> Optional[Dict[str, Any]]:
#         """Get information about a specific tool"""
#         return self.tools.get(tool_id)

#     def list_all_tools(self) -> List[Dict[str, Any]]:
#         """List all available tools"""
#         return list(self.tools.values())

#     def execute_tool(
#         self,
#         tool_id: str,
#         params: Dict[str, Any],
#         files: Optional[Dict[str, Any]] = None,
#         timeout: int = 300
#     ) -> Dict[str, Any]:
#         """
#         Execute a tool via API

#         Args:
#             tool_id: Tool identifier (e.g., 'cover_letter_crafter')
#             params: Tool parameters
#             files: Dictionary of file paths to upload {field_name: file_path}
#             timeout: Request timeout in seconds

#         Returns:
#             Standardized response dictionary
#         """
#         try:
#             tool_config = self.tools.get(tool_id)
#             if not tool_config:
#                 raise ValueError(f"Unknown tool: {tool_id}")

#             base_url = tool_config['base_url']
#             endpoint = tool_config['api_endpoint']
#             method = tool_config['http_method']
#             url = f"{base_url}{endpoint}"

#             logger.info(f"🔧 Calling {tool_id}: {method} {url}")

#             # ============================================================
#             # SPECIAL HANDLING FOR DIRECTORY MAKER - Send file_path as JSON
#             # Directory Maker processes files server-side (supports ZIP)
#             # ============================================================
#             if tool_id == 'directory_maker':
#                 # Get file path from params (passed from meta_orchestrator)
#                 file_path = params.get('file_path')
                
#                 # Build JSON payload with file_path
#                 json_payload = {
#                     'action': params.get('action', 'generate_excel_with_macros'),
#                     'directory_type': params.get('directory_type', 'custom'),
#                     'file_path': file_path,
#                     'data': params.get('data', []),
#                     'options': {
#                         'includeSubfolders': True,
#                         'includeMacros': True,
#                         'output_format': params.get('output_format', 'xlsm')
#                     }
#                 }
                
#                 logger.info(f"📁 Directory Maker file_path: {file_path}")
                
#                 # Check if ZIP file
#                 if file_path and file_path.lower().endswith('.zip'):
#                     logger.info(f"📦 ZIP file detected - Directory Maker will extract and process")
                
#                 response = self.session.request(
#                     method=method,
#                     url=url,
#                     json=json_payload,
#                     timeout=timeout
#                 )
                
#                 response.raise_for_status()
#                 result = response.json()

#                 return {
#                     'success': True,
#                     'tool_id': tool_id,
#                     'tool_name': tool_config['name'],
#                     'result': result,
#                     'status_code': response.status_code
#                 }
            
#             # ============================================================
#             # STANDARD HANDLING FOR OTHER TOOLS - Multipart file upload
#             # ============================================================
#             files_to_upload = {}
#             if files:
#                 for field_name, file_path in files.items():
#                     if file_path and os.path.exists(file_path):
#                         files_to_upload[field_name] = open(file_path, 'rb')
#                         logger.info(f"📁 Uploading file: {field_name} = {file_path}")

#             try:
#                 if files_to_upload:
#                     response = self.session.request(
#                         method=method,
#                         url=url,
#                         data=params,
#                         files=files_to_upload,
#                         timeout=timeout
#                     )
#                 else:
#                     response = self.session.request(
#                         method=method,
#                         url=url,
#                         json=params,
#                         timeout=timeout
#                     )

#                 response.raise_for_status()
#                 result = response.json()

#                 return {
#                     'success': True,
#                     'tool_id': tool_id,
#                     'tool_name': tool_config['name'],
#                     'result': result,
#                     'status_code': response.status_code
#                 }

#             finally:
#                 # Close all file handles
#                 for f in files_to_upload.values():
#                     try:
#                         f.close()
#                     except Exception:
#                         pass

#         except requests.exceptions.Timeout:
#             logger.error(f"Timeout calling {tool_id}")
#             return {
#                 'success': False,
#                 'tool_id': tool_id,
#                 'error': f'Request timeout after {timeout} seconds',
#                 'error_type': 'timeout_error'
#             }
#         except requests.exceptions.ConnectionError:
#             logger.error(f"Connection error calling {tool_id}")
#             return {
#                 'success': False,
#                 'tool_id': tool_id,
#                 'error': f'Could not connect to {url}. Is the service running?',
#                 'error_type': 'connection_error'
#             }
#         except requests.exceptions.HTTPError as e:
#             logger.error(f"HTTP error calling {tool_id}: {e}")
#             return {
#                 'success': False,
#                 'tool_id': tool_id,
#                 'error': f'HTTP error: {e}',
#                 'error_type': 'http_error'
#             }
#         except Exception as e:
#             logger.error(f"Tool execution error for {tool_id}: {e}")
#             return {
#                 'success': False,
#                 'tool_id': tool_id,
#                 'error': str(e),
#                 'error_type': 'internal_error'
#             }

#     def health_check(self, tool_id: str) -> bool:
#         """
#         Check if a tool is healthy

#         Args:
#             tool_id: Tool identifier

#         Returns:
#             True if healthy, False otherwise
#         """
#         try:
#             tool_config = self.tools.get(tool_id)
#             if not tool_config:
#                 return False

#             base_url = tool_config['base_url']
#             health_endpoint = tool_config.get('health_endpoint', '/health')
#             url = f"{base_url}{health_endpoint}"

#             response = self.session.get(url, timeout=5)
#             return response.status_code == 200
#         except Exception:
#             return False

#     def health_check_all(self) -> Dict[str, bool]:
#         """
#         Check health status of all tools

#         Returns:
#             Dictionary mapping tool_id to health status
#         """
#         return {tool_id: self.health_check(tool_id) for tool_id in self.tools}




"""
Unified API Client for Vachi.ai Tools
UPDATED: Added Directory Maker ZIP file support
UPDATED: Added Cover Letter Crafter Tool (port 5010)
FIXED: Directory Maker now sends file content as base64 instead of file path
"""

import requests
import yaml
import logging
import os
import base64
from pathlib import Path
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)


class VachiAPIClient:
    """Unified API client for all Vachi.ai tools"""

    def __init__(self, catalog_path: Optional[str] = None):
        if catalog_path is None:
            catalog_path = Path(__file__).parent / 'tool_catalog.yaml'

        # If catalog exists, load it; otherwise use hardcoded config
        if Path(catalog_path).exists():
            with open(catalog_path, 'r') as f:
                catalog = yaml.safe_load(f)
                self.tools = {tool['id']: tool for tool in catalog['tools']}
        else:
            # Hardcoded configuration (fallback)
            logger.warning("tool_catalog.yaml not found, using hardcoded configuration")
            self.tools = self._get_default_tools()

        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'VachiAI-ChatAssistant/1.0'})

        logger.info(f"✅ VachiAPIClient initialized with {len(self.tools)} tools")

    def _get_default_tools(self) -> Dict[str, Dict[str, Any]]:
        """
        Default tool configuration (used if tool_catalog.yaml not found)
        """
        return {
            'accufund_formatter': {
                'id': 'accufund_formatter',
                'name': 'Accufund Formatter',
                'description': 'Format Excel files for Accufund accounting system import',
                'category': 'accounting',
                'base_url': 'http://localhost:5000',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5000
            },
            'tracker_1099': {
                'id': 'tracker_1099',
                'name': '1099 Tracker',
                'description': 'Track and classify vendors for 1099 tax reporting',
                'category': 'tax',
                'base_url': 'http://localhost:5001',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5001
            },
            'directory_maker': {
                'id': 'directory_maker',
                'name': 'Directory Maker',
                'description': 'Creates formatted directories from Excel/CSV/ZIP data',
                'category': 'document_generation',
                'base_url': 'http://localhost:3000',
                'api_endpoint': '/api/v1/execute',
                'info_endpoint': '/api/v1/info',
                'health_endpoint': '/health',
                'http_method': 'POST',
                'port': 3000,
                'required_params': ['file'],
                'optional_params': ['directory_type', 'output_format', 'template']
            },
            'gl_comparison': {
                'id': 'gl_comparison',
                'name': 'GL Comparison Tool',
                'description': 'Compare AP Aging with General Ledger to identify discrepancies',
                'category': 'accounting',
                'base_url': 'http://localhost:5003',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5003
            },
            'capital_outlay': {
                'id': 'capital_outlay',
                'name': 'Capital Addition Sampling & Testwork',
                'description': 'Comprehensive capital expenditure analysis and audit workpaper generation',
                'category': 'audit',
                'base_url': 'http://localhost:5005',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5005
            },
            'audit_liability': {
                'id': 'audit_liability',
                'name': 'Audit Liability Tool',
                'description': 'Analyze subsequent period payments to identify unrecorded liabilities',
                'category': 'audit',
                'base_url': 'http://localhost:5006',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5006
            },
            'soc1_process_control': {
                'id': 'soc1_process_control',
                'name': 'SOC-1 Process Control Analysis',
                'description': 'AI-powered document processing for SOC-1 audit controls with OCR and N8N integration',
                'category': 'audit',
                'base_url': 'http://localhost:5007',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5007
            },
            'securities_deposits': {
                'id': 'securities_deposits',
                'name': 'Securities Deposits Analysis',
                'description': 'AI-powered analysis of securities deposits for audit purposes',
                'category': 'audit',
                'base_url': 'http://localhost:5008',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5008
            },
            'rrf_generator': {
                'id': 'rrf_generator',
                'name': 'RRF Generator',
                'description': 'Generate Letter of Instruction from RRF-1 PDF forms by extracting data and populating Word templates',
                'category': 'tax',
                'base_url': 'http://localhost:5009',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5009
            },
            'cover_letter_crafter': {
                'id': 'cover_letter_crafter',
                'name': 'Cover Letter Crafter',
                'description': 'Generate tax return cover letters from Excel data containing Form 990 instructions',
                'category': 'tax',
                'base_url': 'http://localhost:5010',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5010
            },
            'rm_testwork': {
                'id': 'rm_testwork',
                'name': 'R&M Testwork Agent',
                'description': 'Audit tool for Repair & Maintenance expense testing to identify potential capitalization errors',
                'category': 'audit',
                'base_url': 'http://localhost:5011',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5011
            },
            'je_testwork': {
                'id': 'je_testwork',
                'name': 'Journal Entry Testwork Agent',
                'description': 'AI-powered audit tool for journal entry risk analysis, sample selection, and workpaper generation',
                'category': 'audit',
                'base_url': 'http://localhost:5012',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5012
            },
            'prepaid_expense_analysis': {
                'id': 'prepaid_expense_analysis',
                'name': 'Prepaid Expense Analysis',
                'description': 'Analyze prepaid expenses by comparing GL, TB, and invoice data',
                'category': 'audit',
                'base_url': 'http://localhost:5013',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/api/v1/health',
                'port': 5013
            },
            'rrf_status_tracker': {
                'id': 'rrf_status_tracker',
                'name': 'RRF Status Tracker',
                'description': 'Check charity registration status for multiple EINs and update Monday.com',
                'category': 'compliance',
                'base_url': 'http://localhost:5015',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5015
            },
            'budget_preparation': {
                'id': 'budget_preparation',
                'name': 'Budget Preparation Assistance',
                'description': 'AI-powered budget preparation with MongoDB storage, file handling, and Gemini recommendations',
                'category': 'financial_management',
                'base_url': 'http://localhost:5016',
                'api_endpoint': '/api/budgets',
                'http_method': 'POST',
                'health_endpoint': '/api/health',
                'port': 5016
            },
            'py_mapper_990': {
                'id': 'py_mapper_990',
                'name': '990 PY Mapper',
                'description': 'Process Excel files for 990 Prior Year mapping (SOR, SOFE, SOFP sheets)',
                'category': 'tax',
                'base_url': 'http://localhost:5017',
                'api_endpoint': '/api/v1/execute',
                'http_method': 'POST',
                'health_endpoint': '/health',
                'port': 5017
            }
        }

    def get_tool_info(self, tool_id: str) -> Optional[Dict[str, Any]]:
        """Get information about a specific tool"""
        return self.tools.get(tool_id)

    def list_all_tools(self) -> List[Dict[str, Any]]:
        """List all available tools"""
        return list(self.tools.values())

    def execute_tool(
        self,
        tool_id: str,
        params: Dict[str, Any],
        files: Optional[Dict[str, Any]] = None,
        timeout: int = 300
    ) -> Dict[str, Any]:
        """
        Execute a tool via API

        Args:
            tool_id: Tool identifier (e.g., 'cover_letter_crafter')
            params: Tool parameters
            files: Dictionary of file paths to upload {field_name: file_path}
            timeout: Request timeout in seconds

        Returns:
            Standardized response dictionary
        """
        try:
            tool_config = self.tools.get(tool_id)
            if not tool_config:
                raise ValueError(f"Unknown tool: {tool_id}")

            base_url = tool_config['base_url']
            endpoint = tool_config['api_endpoint']
            method = tool_config['http_method']
            url = f"{base_url}{endpoint}"

            logger.info(f"🔧 Calling {tool_id}: {method} {url}")

            # ============================================================
            # SPECIAL HANDLING FOR DIRECTORY MAKER - Send file content as base64
            # Supports: Excel (.xlsx, .xls), CSV (.csv), ZIP (.zip)
            # ============================================================
            if tool_id == 'directory_maker':
                # Get file path from params (passed from meta_orchestrator)
                file_path = params.get('file_path')
                
                logger.info(f"📁 Directory Maker file_path: {file_path}")
                
                # Build JSON payload
                json_payload = {
                    'action': params.get('action', 'generate_excel_with_macros'),
                    'directory_type': params.get('directory_type', 'custom'),
                    'data': params.get('data', []),
                    'options': {
                        'includeSubfolders': True,
                        'includeMacros': True,
                        'output_format': params.get('output_format', 'xlsm')
                    }
                }
                
                # Read file and send as base64 (works across different servers)
                if file_path and os.path.exists(file_path):
                    file_ext = os.path.splitext(file_path)[1].lower()
                    
                    with open(file_path, 'rb') as f:
                        file_content = f.read()
                    
                    file_base64 = base64.b64encode(file_content).decode('utf-8')
                    file_name = os.path.basename(file_path)
                    
                    json_payload['file_data'] = {
                        'filename': file_name,
                        'content': file_base64,
                        'extension': file_ext,
                        'size': len(file_content)
                    }
                    
                    logger.info(f"📦 Sending file as base64: {file_name} ({len(file_content)} bytes)")
                    
                    if file_ext == '.zip':
                        logger.info(f"📦 ZIP file detected")
                    elif file_ext in ['.xlsx', '.xls']:
                        logger.info(f"📊 Excel file detected")
                    elif file_ext == '.csv':
                        logger.info(f"📋 CSV file detected")
                else:
                    logger.warning(f"⚠️ File not found: {file_path}")
                
                response = self.session.request(
                    method=method,
                    url=url,
                    json=json_payload,
                    timeout=timeout
                )
                
                response.raise_for_status()
                result = response.json()

                return {
                    'success': True,
                    'tool_id': tool_id,
                    'tool_name': tool_config['name'],
                    'result': result,
                    'status_code': response.status_code
                }
            
            # ============================================================
            # STANDARD HANDLING FOR OTHER TOOLS - Multipart file upload
            # ============================================================
            files_to_upload = {}
            if files:
                for field_name, file_path in files.items():
                    if file_path and os.path.exists(file_path):
                        files_to_upload[field_name] = open(file_path, 'rb')
                        logger.info(f"📁 Uploading file: {field_name} = {file_path}")

            try:
                if files_to_upload:
                    response = self.session.request(
                        method=method,
                        url=url,
                        data=params,
                        files=files_to_upload,
                        timeout=timeout
                    )
                else:
                    response = self.session.request(
                        method=method,
                        url=url,
                        json=params,
                        timeout=timeout
                    )

                response.raise_for_status()
                result = response.json()

                return {
                    'success': True,
                    'tool_id': tool_id,
                    'tool_name': tool_config['name'],
                    'result': result,
                    'status_code': response.status_code
                }

            finally:
                # Close all file handles
                for f in files_to_upload.values():
                    try:
                        f.close()
                    except Exception:
                        pass

        except requests.exceptions.Timeout:
            logger.error(f"Timeout calling {tool_id}")
            return {
                'success': False,
                'tool_id': tool_id,
                'error': f'Request timeout after {timeout} seconds',
                'error_type': 'timeout_error'
            }
        except requests.exceptions.ConnectionError:
            logger.error(f"Connection error calling {tool_id}")
            return {
                'success': False,
                'tool_id': tool_id,
                'error': f'Could not connect to {url}. Is the service running?',
                'error_type': 'connection_error'
            }
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error calling {tool_id}: {e}")
            return {
                'success': False,
                'tool_id': tool_id,
                'error': f'HTTP error: {e}',
                'error_type': 'http_error'
            }
        except Exception as e:
            logger.error(f"Tool execution error for {tool_id}: {e}")
            return {
                'success': False,
                'tool_id': tool_id,
                'error': str(e),
                'error_type': 'internal_error'
            }

    def health_check(self, tool_id: str) -> bool:
        """
        Check if a tool is healthy

        Args:
            tool_id: Tool identifier

        Returns:
            True if healthy, False otherwise
        """
        try:
            tool_config = self.tools.get(tool_id)
            if not tool_config:
                return False

            base_url = tool_config['base_url']
            health_endpoint = tool_config.get('health_endpoint', '/health')
            url = f"{base_url}{health_endpoint}"

            response = self.session.get(url, timeout=5)
            return response.status_code == 200
        except Exception:
            return False

    def health_check_all(self) -> Dict[str, bool]:
        """
        Check health status of all tools

        Returns:
            Dictionary mapping tool_id to health status
        """
        return {tool_id: self.health_check(tool_id) for tool_id in self.tools}