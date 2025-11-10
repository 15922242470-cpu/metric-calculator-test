class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        """
        计算数据的平均值
        
        Args:
            data: 数字列表
            
        Returns:
            float: 平均值
            
        Raises:
            ValueError: 当输入为空列表或None时
            TypeError: 当输入不是列表或可迭代对象时
        """
        if data is None:
            raise ValueError("输入数据不能为 None")
        
        if not isinstance(data, (list, tuple)):
            raise TypeError("输入数据必须是列表或元组")
        
        if len(data) == 0:
            raise ValueError("输入数据不能为空列表")
        
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        """
        计算预测准确率
        
        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表
            
        Returns:
            float: 准确率（0到1之间）
            
        Raises:
            ValueError: 当输入为空列表、None或长度不匹配时
            TypeError: 当输入不是列表或可迭代对象时
        """
        if y_true is None or y_pred is None:
            raise ValueError("输入数据不能为 None")
        
        if not isinstance(y_true, (list, tuple)) or not isinstance(y_pred, (list, tuple)):
            raise TypeError("输入数据必须是列表或元组")
        
        if len(y_true) == 0 or len(y_pred) == 0:
            raise ValueError("输入数据不能为空列表")
        
        if len(y_true) != len(y_pred):
            raise ValueError(f"y_true 和 y_pred 的长度必须相同，但得到 {len(y_true)} 和 {len(y_pred)}")
        
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        """
        添加一个指标结果
        
        Args:
            name: 指标名称
            value: 指标值
        """
        self.results.append((name, value))
    
    def get_results(self):
        """
        获取所有指标结果
        
        Returns:
            list: 包含 (name, value) 元组的列表
        """
        return self.results
